const fs = require('fs');
const path = require('path');

const DATA_FILE = path.join(__dirname, '../data.json');

const EXCLUDED_REPOS = new Set([
  'session-vault-api',
  'robin-private-exib-01',
  'robin-exib-thumbs',
  'olamami',
  'olamami-2',
  'gitrouter-storage-disk',
  'james-anatomy-accounts',
  'james-anatomy-storage',
  'mr-capsules-content',
  'beenchat'
]);

const EXCLUDED_PREFIXES = [
  'robin-exib-vault-',
  'james-anatomy-plates-mount-'
];

// Map alias repo names/URLs to their canonical catalog entry.
const REPO_ALIASES = {
  'dr-been': 'doctortablet'
};

const URL_ALIASES = {
  'https://dr-been.vercel.app': 'https://doctortablet.vercel.app'
};

function isExcludedRepo(repoNameLower) {
  return (
    EXCLUDED_REPOS.has(repoNameLower) ||
    EXCLUDED_PREFIXES.some(prefix => repoNameLower.startsWith(prefix))
  );
}

function normalizeUrl(url) {
  const normalized = (url || '').trim().toLowerCase().replace(/\/+$/, '');
  return URL_ALIASES[normalized] || normalized;
}

function normalizeSlug(str) {
  return (str || '').toLowerCase().replace(/[^a-z0-9]/g, '');
}

function findMatchedItem(items, repo) {
  const homeUrl = normalizeUrl(repo.homepage);
  const repoUrl = normalizeUrl(repo.html_url);
  const rawNameLower = (repo.name || '').toLowerCase();
  const rawSlug = normalizeSlug(repo.name);
  const aliasedSlug = REPO_ALIASES[rawNameLower] ? normalizeSlug(REPO_ALIASES[rawNameLower]) : rawSlug;

  return items.find(item => {
    const itemLink = normalizeUrl(item.link);
    const itemRepo = normalizeUrl(item.repo_link);
    const itemWeb = normalizeUrl(item.web_link);
    const itemSlug = normalizeSlug(item.title);

    if (repoUrl && (itemLink === repoUrl || itemRepo === repoUrl)) return true;
    if (homeUrl && (itemLink === homeUrl || itemWeb === homeUrl)) return true;
    if (rawSlug && (itemSlug === rawSlug || itemSlug === aliasedSlug)) return true;
    return false;
  });
}

function nextProjectId(items) {
  const maxId = items
    .filter(i => i.type === 'projects' && /^\d+$/.test(i.id || ''))
    .reduce((max, i) => Math.max(max, parseInt(i.id, 10)), 0);
  return String(maxId + 1).padStart(2, '0');
}

function nextExtensionId(items) {
  const maxId = items
    .filter(i => i.type === 'extensions' && /^EXT-\d+$/i.test(i.id || ''))
    .reduce((max, i) => Math.max(max, parseInt(i.id.split('-')[1], 10)), 0);
  return `EXT-${String(maxId + 1).padStart(2, '0')}`;
}

async function sync() {
  console.log('Starting GitHub sync...');

  let localData = { projects: [], extensions: [], research: [], certificates: [], repos: [] };
  if (fs.existsSync(DATA_FILE)) {
    const raw = fs.readFileSync(DATA_FILE, 'utf8');
    localData = JSON.parse(raw);
  }

  let allCatalogItems = [
    ...(localData.projects || []).map(item => ({ ...item, type: 'projects' })),
    ...(localData.extensions || []).map(item => ({ ...item, type: 'extensions' })),
    ...(localData.research || []).map(item => ({ ...item, type: 'research' })),
    ...(localData.certificates || []).map(item => ({ ...item, type: 'certificates' })),
    ...(localData.repos || []).map(item => ({ ...item, type: 'repos' }))
  ];

  try {
    const res = await fetch('https://api.github.com/users/alchemist4real/repos?per_page=100&sort=updated', {
      headers: {
        'User-Agent': 'alchemist4real-sync-bot'
      }
    });

    if (!res.ok) {
      throw new Error(`GitHub API returned ${res.status} ${res.statusText}`);
    }

    const ghData = await res.json();

    ghData.forEach(repo => {
      const repoNameLower = (repo.name || '').toLowerCase();
      if (repo.fork || repo.private || isExcludedRepo(repoNameLower)) {
        return;
      }

      const descLower = (repo.description || '').toLowerCase();
      const topics = Array.isArray(repo.topics) ? repo.topics : [];
      const isExtension =
        repoNameLower.includes('extension') ||
        repoNameLower.includes('autofill') ||
        repoNameLower.includes('timemaru') ||
        repoNameLower.includes('ninja') ||
        repoNameLower.includes('freehand') ||
        descLower.includes('ekstensi') ||
        descLower.includes('extension') ||
        topics.some(t => t.toLowerCase().includes('extension'));

      const matchedItem = findMatchedItem(allCatalogItems, repo);

      if (matchedItem) {
        if (repo.html_url && !matchedItem.repo_link) {
          matchedItem.repo_link = repo.html_url;
        }
        if (repo.homepage && matchedItem.type === 'repos') {
          matchedItem.type = 'projects';
          matchedItem.id = nextProjectId(allCatalogItems);
          matchedItem.link = repo.homepage;
          matchedItem.repo_link = repo.html_url;
        }
        if (isExtension && matchedItem.type === 'repos') {
          matchedItem.type = 'extensions';
          matchedItem.id = nextExtensionId(allCatalogItems);
        }
        return;
      }

      const rawDesc = repo.description || `open source repository for ${repo.name}`;
      const cleanDesc = rawDesc.replace(/^(a|an|the)\s+/i, '').toLowerCase().replace(/[\.\s]+$/, '');
      const hasHomepage = Boolean(repo.homepage && repo.homepage.trim());
      const targetType = isExtension ? 'extensions' : (hasHomepage ? 'projects' : 'repos');
      const newId =
        targetType === 'projects'
          ? nextProjectId(allCatalogItems)
          : targetType === 'extensions'
            ? nextExtensionId(allCatalogItems)
            : `GH-${repo.name.replace(/[^a-zA-Z0-9]/g, '').substring(0, 3).toUpperCase()}`;

      allCatalogItems.push({
        id: newId,
        title: repo.name.toUpperCase().replace(/[-_]+/g, ' '),
        description: cleanDesc,
        tags: topics.length > 0 ? topics.slice(0, 3) : (repo.language ? [repo.language] : ['Code']),
        link: hasHomepage ? repo.homepage : repo.html_url,
        repo_link: repo.html_url,
        type: targetType
      });
    });

    console.log('GitHub sync successful. Rebuilding data.json...');

    const newData = { projects: [], extensions: [], research: [], certificates: [], repos: [] };
    const seenKeys = new Set();

    allCatalogItems.forEach(item => {
      const type = item.type || 'repos';
      const dedupeKey =
        type === 'research'
          ? `research:${normalizeSlug(item.file_name || item.title)}`
          : type === 'certificates'
            ? `certificates:${normalizeSlug(item.file_name || item.id || item.title)}`
            : `${normalizeUrl(item.repo_link) || normalizeUrl(item.link) || normalizeSlug(item.title)}`;

      if (seenKeys.has(dedupeKey)) return;
      seenKeys.add(dedupeKey);

      const cleanItem = { ...item };
      delete cleanItem.type;

      if (newData[type]) {
        newData[type].push(cleanItem);
      } else {
        newData.repos.push(cleanItem);
      }
    });

    fs.writeFileSync(DATA_FILE, JSON.stringify(newData, null, 2), 'utf8');
    console.log(
      `Done! Projects: ${newData.projects.length}, Extensions: ${newData.extensions.length}, Research: ${newData.research.length}, Certificates: ${newData.certificates.length}, Repos: ${newData.repos.length}`
    );
  } catch (err) {
    console.error('Failed to sync:', err);
    process.exit(1);
  }
}

sync();
