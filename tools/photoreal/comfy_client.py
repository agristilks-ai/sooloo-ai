import requests,json,time,random,sys
P=open('/home/claude/.secrets/comfy_pw').read().strip(); import os; B=os.environ.get('COMFY_URL','https://<pod-id>-8188.proxy.runpod.net'); A=('a',P)
def run(g):
    r=requests.post(B+'/prompt',auth=A,json={'prompt':g,'client_id':'claude'},timeout=60).json()
    if 'prompt_id' not in r: raise Exception(str(r)[:800])
    pid=r['prompt_id']
    while True:
        time.sleep(5); h=requests.get(B+'/history/'+pid,auth=A,timeout=60).json()
        if pid in h:
            st=h[pid].get('status',{})
            if st.get('status_str')=='error': raise Exception(json.dumps(st)[:800])
            if st.get('completed'): return h[pid]['outputs']
def fetch(o,dst):
    for node in o.values():
        for k in ('images','gifs','videos','video'):
            for it in node.get(k,[]):
                d=requests.get(B+'/view',auth=A,params={'filename':it['filename'],'subfolder':it.get('subfolder',''),'type':it.get('type','output')},timeout=300).content
                open(dst,'wb').write(d); return dst
def upload(path,name):
    r=requests.post(B+'/upload/image',auth=A,files={'image':(name,open(path,'rb'),'image/png')},data={'overwrite':'true'},timeout=120); return r.json()['name']
NEG='blurry, low quality, cartoon, illustration, painting, anime, text, watermark, logo, modern clothing, modern cars, plastic, distorted faces, extra fingers'
def img_graph(prompt,seed,w=1664,h=928):
    return {'1':{'class_type':'UNETLoader','inputs':{'unet_name':'qwen_image_fp8_e4m3fn.safetensors','weight_dtype':'default'}},
    '2':{'class_type':'LoraLoaderModelOnly','inputs':{'model':['1',0],'lora_name':'Qwen-Image-Lightning-8steps-V1.1.safetensors','strength_model':1.0}},
    '3':{'class_type':'ModelSamplingAuraFlow','inputs':{'model':['2',0],'shift':3.1}},
    '4':{'class_type':'CLIPLoader','inputs':{'clip_name':'qwen_2.5_vl_7b_fp8_scaled.safetensors','type':'qwen_image'}},
    '5':{'class_type':'CLIPTextEncode','inputs':{'clip':['4',0],'text':prompt}},
    '6':{'class_type':'CLIPTextEncode','inputs':{'clip':['4',0],'text':NEG}},
    '7':{'class_type':'EmptySD3LatentImage','inputs':{'width':w,'height':h,'batch_size':1}},
    '8':{'class_type':'KSampler','inputs':{'model':['3',0],'positive':['5',0],'negative':['6',0],'latent_image':['7',0],'seed':seed,'steps':8,'cfg':1.0,'sampler_name':'euler','scheduler':'simple','denoise':1.0}},
    '9':{'class_type':'VAELoader','inputs':{'vae_name':'qwen_image_vae.safetensors'}},
    '10':{'class_type':'VAEDecode','inputs':{'samples':['8',0],'vae':['9',0]}},
    '11':{'class_type':'SaveImage','inputs':{'images':['10',0],'filename_prefix':'jt_img'}}}
def vid_graph(image_name,prompt,seed,w=1280,h=720,length=81):
    g={'1':{'class_type':'UNETLoader','inputs':{'unet_name':'wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors','weight_dtype':'default'}},
    '2':{'class_type':'UNETLoader','inputs':{'unet_name':'wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors','weight_dtype':'default'}},
    '3':{'class_type':'LoraLoaderModelOnly','inputs':{'model':['1',0],'lora_name':'wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors','strength_model':1.0}},
    '4':{'class_type':'LoraLoaderModelOnly','inputs':{'model':['2',0],'lora_name':'wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors','strength_model':1.0}},
    '5':{'class_type':'ModelSamplingSD3','inputs':{'model':['3',0],'shift':5.0}},
    '6':{'class_type':'ModelSamplingSD3','inputs':{'model':['4',0],'shift':5.0}},
    '7':{'class_type':'CLIPLoader','inputs':{'clip_name':'umt5_xxl_fp8_e4m3fn_scaled.safetensors','type':'wan'}},
    '8':{'class_type':'CLIPTextEncode','inputs':{'clip':['7',0],'text':prompt}},
    '9':{'class_type':'CLIPTextEncode','inputs':{'clip':['7',0],'text':'static, frozen, blurry, distorted, morphing, extra limbs, text, watermark, cartoon'}},
    '10':{'class_type':'VAELoader','inputs':{'vae_name':'wan_2.1_vae.safetensors'}},
    '11':{'class_type':'LoadImage','inputs':{'image':image_name}},
    '12':{'class_type':'WanImageToVideo','inputs':{'positive':['8',0],'negative':['9',0],'vae':['10',0],'width':w,'height':h,'length':length,'batch_size':1,'start_image':['11',0]}},
    '13':{'class_type':'KSamplerAdvanced','inputs':{'model':['5',0],'add_noise':'enable','noise_seed':seed,'steps':4,'cfg':1.0,'sampler_name':'euler','scheduler':'simple','positive':['12',0],'negative':['12',1],'latent_image':['12',2],'start_at_step':0,'end_at_step':2,'return_with_leftover_noise':'enable'}},
    '14':{'class_type':'KSamplerAdvanced','inputs':{'model':['6',0],'add_noise':'disable','noise_seed':seed,'steps':4,'cfg':1.0,'sampler_name':'euler','scheduler':'simple','positive':['12',0],'negative':['12',1],'latent_image':['13',0],'start_at_step':2,'end_at_step':10000,'return_with_leftover_noise':'disable'}},
    '15':{'class_type':'VAEDecode','inputs':{'samples':['14',0],'vae':['10',0]}},
    '16':{'class_type':'CreateVideo','inputs':{'images':['15',0],'fps':16}},
    '17':{'class_type':'SaveVideo','inputs':{'video':['16',0],'filename_prefix':'jt_vid','format':'mp4','codec':'h264'}}}
    return g
