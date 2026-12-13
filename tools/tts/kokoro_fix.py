"""Kokoro (am_michael) narration with pronunciation fixes applied on the phoneme string.
Owner liked Kokoro but heard a few mispronounced words (2026-12-13). Add fixes to FIX as they are found."""
from kokoro_onnx import Kokoro
FIX = {
    'ɚɹˈaʊnd': 'əɹˈaʊnd',   # "around" was read "er-round"
    'fˈɪftiːn': 'fɪftˈiːn',  # "fifteen" stress on second syllable
}
def say(k: Kokoro, text: str, voice='am_michael', speed=0.92):
    ph = k.tokenizer.phonemize(text, 'en-us')
    for a, b in FIX.items():
        ph = ph.replace(a, b)
    return k.create(ph, voice=voice, speed=speed, is_phonemes=True)
