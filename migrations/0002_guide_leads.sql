CREATE TABLE IF NOT EXISTS guide_leads (email TEXT NOT NULL, guide TEXT NOT NULL, consented_at TEXT NOT NULL, PRIMARY KEY (email, guide));
