import urllib.request
import json
import os

EXCLUDED_REPOS = {
    "session-vault-api",
    "robin-private-exib-01",
    "robin-exib-thumbs",
    "olamami",
    "olamami-2",
    "gitrouter-storage-disk",
    "james-anatomy-accounts",
    "james-anatomy-storage",
    "mr-capsules-content",
    "beenchat",
}

EXCLUDED_PREFIXES = (
    "robin-exib-vault-",
    "james-anatomy-plates-mount-",
)

REPO_ALIASES = {
    "dr-been": "doctortablet",
}


def is_excluded_repo(name_key: str) -> bool:
    return name_key in EXCLUDED_REPOS or any(
        name_key.startswith(prefix) for prefix in EXCLUDED_PREFIXES
    )

VERCEL_DEPLOYMENTS = {
    "james-anatomy-web": "https://james-anatomy-web.vercel.app",
    "thisnotafuckinmusic": "https://thisnotafuckinmusic.vercel.app",
    "ruangrobin": "https://ruangrobin.vercel.app",
    "gamblingwithprincencit": "https://gamblingwithprincencit.vercel.app",
    "remote4real": "https://remote4real-showcase.vercel.app",
    "alchemist4real": "https://alchemist4real.vercel.app",
    "beenhollow": "https://beenhollow.vercel.app",
    "photoboothapp-maple2026": "https://photoboothapp-maple2026.vercel.app",
    "markitdowninweb": "https://markitdowninweb.vercel.app",
    "mr-capsules": "https://mr-capsules.vercel.app",
    "soyproteinbyaltaf": "https://soyproteinbyaltaf.vercel.app",
    "prisma-rdk-guide": "https://prisma-rdk-guide.vercel.app",
    "msgfromoracle": "https://msgfromoracle.vercel.app",
    "nosmoke": "https://nosmoke-six.vercel.app",
    "beentexter": "https://beentexter.vercel.app",
    "beenboxd": "https://beenboxd.vercel.app",
    "hipertensimengintaigenz": "https://hipertensimengintaigenz.vercel.app",
    "saynotocholestrol": "https://saynotocholestrol.vercel.app",
    "fuckallrapist": "https://fuckallrapist.vercel.app",
    "saynotodrugs": "https://saynotodrugs-two.vercel.app",
    "aetherial": "https://aetherial-beta.vercel.app",
    "beencode": "https://beencode.vercel.app",
}

CUSTOM_TITLES = {
    "james-anatomy-web": "JAMES'S ANATOMY",
    "thisnotafuckinmusic": "THISNOTAFUCKINMUSIC",
    "ruangrobin": "RUANGROBIN",
    "gamblingwithprincencit": "GAMBLING WITH PRINCENCIT",
    "remote4real": "REMOTE4REAL",
    "photoboothapp-maple2026": "PHOTOBOOTH APP MAPLE 2026",
    "mr-capsules": "MR CAPSULES",
    "markitdowninweb": "MARKITDOWN IN WEB",
    "hipertensimengintaigenz": "HIPERTENSI MENGINTAI GEN Z",
    "saynotocholestrol": "SAY NO TO CHOLESTEROL",
    "omniform-autofiller": "OMNIFORM AUTOFILLER",
    "peerassess-ninja": "PEERASSESS NINJA",
    "saynotodrugs": "#SayNoToDrugs",
    "fuckallrapist": "#FuckAllRapist",
    "soyproteinbyaltaf": "NUTRI SOY BY ALTAF",
    "soalganjilgenap": "SOAL GANJIL GENAP",
    "msgfromoracle": "MSG FROM ORACLE",
    "dr-joker": "DR. JOKER",
    "agy-rig": "AGY RIG",
    "logbook-3-1-skill": "LOGBOOK 3.1 SKILL",
    "been-miner": "BEEN MINER",
}

STANDARDIZED_DESCRIPTIONS = {
    "james-anatomy-web": "netter x ta2 anatomy flashcard pwa for medical exams",
    "thisnotafuckinmusic": "win98 dual-hand gesture synth, dj console & lo-fi camcorder",
    "ruangrobin": "pure typographic a4 monograph & quiet poetry platform",
    "gamblingwithprincencit": "pathology flashcard web app with controller & shuffle modes",
    "remote4real": "ultra-low latency wireless pc touchpad & gamepad controller",
    "alchemist4real": "portfolio architecture, modular warehouse & dual-identity core",
    "beenhollow": "ephemeral p2p file & real-time message sharing",
    "photoboothapp-maple2026": "interactive digital photobooth & burnout assessment app",
    "markitdowninweb": "multi-format document to markdown web converter",
    "mr-capsules": "comprehensive medical study platform & lecture archive",
    "freehand4real": "ai hand gesture & air cursor controller for chrome & edge",
    "omniform-autofiller": "google forms autofill extension with react-safe injection",
    "peerassess-ninja": "google forms automation tool for peer assessments",
    "timemaru": "productivity suite with interactive pixel art demon",
    "hipertensimengintaigenz": "interactive hypertension education platform for gen z",
    "saynotocholestrol": "interactive cholesterol & cardiovascular education",
    "fuckallrapist": "anti-sexual violence & bystander action guide",
    "saynotodrugs": "interactive drug education & certification simulator",
    "aetherial": "spatial cognition assessment & mental rotation exercise",
    "beencode": "industrial matrix encoder & terminal utility",
    "soyproteinbyaltaf": "ai nutrition coach & qr redemption habit tracker",
    "prisma-rdk-guide": "blockchain prescription verification architecture",
    "msgfromoracle": "sarcastic ai oracle analyzing news & market odds",
    "nosmoke": "nicotine urge regulation & cessation landing page",
    "beentexter": "tactile retro-calculator style text generator",
    "beenboxd": "ai-assisted letterboxd movie logger & exporter",
    "been-miner": "lightweight windows desktop crypto-mining workstation manager",
    "tema": "autonomous editorial motion graphics & video synthesis agent",
    "dr-joker": "autonomous practical exam reverse-engineering & prediction swarm",
    "agy-rig": "multi-account dock, parallel runner & quota monitor for antigravity",
    "logbook-3-1-skill": "medical pbl logbook expert skill with 7 quality guardrails",
    "soalganjilgenap": "odd-even speed accuracy test generator for psych exams",
}

CUSTOM_TAGS = {
    "james-anatomy-web": ["Anatomy", "PWA", "Medical"],
    "thisnotafuckinmusic": ["WebAudio", "MediaPipe", "Win98"],
    "ruangrobin": ["Typography", "Monograph", "Editorial"],
    "gamblingwithprincencit": ["Pathology", "Flashcards", "Medical"],
    "remote4real": ["Low-Latency", "Gamepad", "Touchpad"],
    "alchemist4real": ["Identity", "Portfolio", "Three.js"],
    "beenhollow": ["P2P", "File-Sharing", "Real-Time"],
    "photoboothapp-maple2026": ["Photobooth", "Canvas-API", "CIMSA"],
    "markitdowninweb": ["Markdown", "Converter", "Utility"],
    "mr-capsules": ["Medical", "Platform", "Archive"],
    "freehand4real": ["Chrome-Extension", "Gesture-AI", "Cursor"],
    "omniform-autofiller": ["Chrome-Extension", "GForm", "Automation"],
    "peerassess-ninja": ["Chrome-Extension", "Automation", "Education"],
    "timemaru": ["Extension", "Productivity", "Pixel-Art"],
    "hipertensimengintaigenz": ["Health", "Hypertension", "Gen-Z"],
    "saynotocholestrol": ["Education", "Health", "Cardiology"],
    "fuckallrapist": ["Anti-Violence", "Consent", "Guide"],
    "saynotodrugs": ["Anti-Drugs", "Education", "Certificate"],
    "aetherial": ["Spatial", "Cognition", "Neuro"],
    "beencode": ["Encoder", "Matrix", "Terminal"],
    "soyproteinbyaltaf": ["AI", "Nutrition", "Coaching"],
    "prisma-rdk-guide": ["Blockchain", "Healthcare", "AMR"],
    "msgfromoracle": ["AI-Oracle", "News", "Market-Odds"],
    "nosmoke": ["Anti-Smoking", "Bilingual", "Health"],
    "beentexter": ["Retro", "Typography", "Generator"],
    "beenboxd": ["Letterboxd", "AI", "Movies"],
    "been-miner": ["C#", "Desktop", "Crypto"],
    "tema": ["Video-Agent", "Motion", "JavaScript"],
    "dr-joker": ["Python", "Multi-Agent", "Medical"],
    "agy-rig": ["PowerShell", "Antigravity", "CLI"],
    "logbook-3-1-skill": ["Medical", "PBL", "AI-Skill"],
    "soalganjilgenap": ["Psychology", "Testing", "Tool"],
}


def sync():
    print("Fetching latest repos from GitHub API...")
    req = urllib.request.Request(
        "https://api.github.com/users/alchemist4real/repos?per_page=100&sort=updated",
        headers={"User-Agent": "alchemist4real-sync"},
    )

    try:
        with urllib.request.urlopen(req, timeout=20) as res:
            repos = json.loads(res.read().decode("utf-8"))
        with open("scripts/github_repos.json", "w", encoding="utf-8") as f:
            json.dump(repos, f, indent=2)
    except Exception as e:
        print("Error fetching from GitHub:", e)
        if os.path.exists("scripts/github_repos.json"):
            with open("scripts/github_repos.json", "r", encoding="utf-8") as f:
                repos = json.load(f)
        else:
            return

    existing_research = []
    existing_certificates = []
    if os.path.exists("data.json"):
        try:
            with open("data.json", "r", encoding="utf-8") as f:
                existing_data = json.load(f)
                existing_research = existing_data.get("research", [])
                existing_certificates = existing_data.get("certificates", [])
        except Exception:
            existing_research = []
            existing_certificates = []

    repos.sort(key=lambda r: r.get("updated_at", ""), reverse=True)

    projects_list = []
    extensions_list = []
    repos_list = []

    project_counter = 1
    seen_repo_urls = set()

    for r in repos:
        name = r.get("name", "")
        name_key = name.lower()

        if r.get("fork") or r.get("private") or is_excluded_repo(name_key):
            continue

        canonical_key = REPO_ALIASES.get(name_key, name_key)
        if canonical_key != name_key and canonical_key == "doctortablet":
            # Combined under DOCTOR TABLET standalone private clinical workspace entry
            continue

        repo_link = r.get("html_url", f"https://github.com/alchemist4real/{name}")
        if repo_link.lower().rstrip("/") in seen_repo_urls:
            continue
        seen_repo_urls.add(repo_link.lower().rstrip("/"))

        web_link = r.get("homepage") or VERCEL_DEPLOYMENTS.get(name_key, "")
        title = CUSTOM_TITLES.get(name_key, name.upper().replace("-", " ").replace("_", " "))
        desc = STANDARDIZED_DESCRIPTIONS.get(
            name_key,
            (r.get("description") or f"open source {name} project").lower().rstrip("."),
        )
        tags = CUSTOM_TAGS.get(
            name_key,
            r.get("topics")[:3] if r.get("topics") else ([r.get("language")] if r.get("language") else ["Code"]),
        )

        raw_desc = (r.get("description") or "").lower()
        is_ext = (
            "extension" in name_key
            or "autofill" in name_key
            or "timemaru" in name_key
            or "ninja" in name_key
            or "freehand" in name_key
            or "extension" in raw_desc
            or "ekstensi" in raw_desc
        )

        if is_ext:
            extensions_list.append({
                "id": f"EXT-{len(extensions_list)+1:02d}",
                "title": title,
                "description": desc,
                "tags": tags,
                "link": web_link if web_link else repo_link,
                "repo_link": repo_link,
            })
        elif web_link:
            projects_list.append({
                "id": f"{project_counter:02d}",
                "title": title,
                "description": desc,
                "tags": tags,
                "link": web_link,
                "repo_link": repo_link,
            })
            project_counter += 1
        else:
            repos_list.append({
                "id": f"GH-{name.replace('-', '').replace('_', '')[:3].upper()}",
                "title": title,
                "description": desc,
                "tags": tags,
                "link": repo_link,
                "repo_link": repo_link,
            })

    standalone_projects = [
        ("alltruth4real", "ALLTRUTH4REAL", "privacy-first scientific knowledge vault & universal ai connector", ["Research-OS", "AI-Connector", "TypeScript"], "https://alltruth4real.vercel.app"),
        ("pmc-bbi", "PMC BBI", "digital medical survey for hypertension & metabolic syndrome", ["Medical", "Survey", "Next.js"], "https://pmc-bbi.vercel.app"),
        ("archive4free", "ARCHIVE4FREE", "search & download across 163 public domain vaults with epub to pdf", ["PDF", "Archive", "Utility"], "https://archive4free.vercel.app"),
        ("filepunyarobin", "FILEPUNYAROBIN", "pin-protected pdf short link generator with expiry locks", ["PDF", "Security", "Short-Link"], "https://filepunyarobin.vercel.app"),
        ("gitrouter", "GITROUTER", "github & google drive virtual encrypted disk storage router", ["Storage", "Encryption", "TypeScript"], "https://gitrouter-one.vercel.app"),
        ("sartono", "SARTONO", "voice-first ai oral exam simulator for medical students", ["AI-Tutor", "SOCA", "Medical"], "https://sartono.vercel.app"),
        ("beencrypted", "BEENCRYPTED", "zero-knowledge client-side aes-256-gcm encryption vault", ["Crypto", "AES-256", "Security"], "https://beencrypted.vercel.app"),
        ("doctortablet", "DOCTOR TABLET", "digital clinical workspace & private medical knowledge base", ["Medical", "Workspace", "Obsidian"], "https://doctortablet.vercel.app"),
        ("phd-bioengineering-roadmap", "PHD BIOENGINEERING ROADMAP", "academic trajectory roadmap for bioengineering & medtech", ["Academic", "Bioengineering", "Roadmap"], "https://phd-bioengineering-roadmap.vercel.app/"),
        ("dermamaxxing", "DERMAMAXXING", "skin intelligence system for dermatology anamnesis", ["Dermatology", "Skincare", "System"], "https://dermamaxxing.vercel.app/"),
        ("174-three", "174 ARCHIVE", "dark brutalist digital archive & desktop simulation", ["Academic", "Supabase", "Spotify"], "https://174-three.vercel.app/"),
    ]

    existing_titles = {p["title"].lower() for p in projects_list}
    existing_links = {p["link"].lower().rstrip("/") for p in projects_list}
    for _key, stitle, sdesc, stags, slink in standalone_projects:
        if stitle.lower() not in existing_titles and slink.lower().rstrip("/") not in existing_links:
            projects_list.append({
                "id": f"{project_counter:02d}",
                "title": stitle,
                "description": sdesc,
                "tags": stags,
                "link": slink,
            })
            project_counter += 1

    final_data = {
        "projects": projects_list,
        "extensions": extensions_list,
        "research": existing_research,
        "certificates": existing_certificates,
        "repos": repos_list,
    }

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(final_data, f, indent=2)

    print(
        f"Live GitHub Catalog Sync Complete: Projects={len(projects_list)}, Extensions={len(extensions_list)}, Research={len(existing_research)}, Certificates={len(existing_certificates)}, Repos={len(repos_list)}"
    )


if __name__ == "__main__":
    sync()
