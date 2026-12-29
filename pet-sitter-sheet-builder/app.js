/* Pet Sitter Sheet Generator — local-only, no accounts. */
(function () {
  'use strict';

  // ---------- Config ----------
  const SPECIES = ['Dog', 'Cat', 'Bird', 'Rabbit', 'Small pet', 'Reptile', 'Fish', 'Horse', 'Other'];

  const T = (key, label, opts = {}) => Object.assign({ key, label, type: 'text' }, opts);
  const A = (key, label, opts = {}) => Object.assign({ key, label, type: 'textarea', full: true }, opts);

  const PET_SECTIONS = [
    { id: 'feeding', title: 'Feeding', fields: [
      T('food', 'Food & brand', { ph: 'Purina Pro Plan salmon, dry' }),
      T('amount', 'Amount per meal', { ph: '1 cup' }),
      T('times', 'Meal times', { ph: '7 am and 6 pm' }),
      T('water', 'Water', { ph: 'Refill bowl twice daily' }),
      T('treats', 'Treats allowed', { ph: '2 dental chews a day' }),
      T('avoid', 'Never feed', { ph: 'Grapes, chicken, table food' }),
      A('notes', 'Feeding notes', { ph: 'Eats slowly; pick up bowl after 20 min' })
    ]},
    { id: 'meds', title: 'Medications', list: 'items', itemLabel: 'medication', itemFields: [
      T('name', 'Medication', { ph: 'Apoquel' }),
      T('dose', 'Dose', { ph: '16 mg, 1 tablet' }),
      T('when', 'When', { ph: '8 am with breakfast' }),
      T('how', 'How to give', { ph: 'Hide in a pill pocket' }),
      A('notes', 'Notes / side effects', { ph: 'Skip if vomiting and text me' })
    ]},
    { id: 'walks', title: 'Walks & exercise', fields: [
      T('times', 'Walk times', { ph: '7:30 am, noon, 7 pm' }),
      T('length', 'Length', { ph: '20–30 minutes' }),
      T('gear', 'Leash & harness', { ph: 'Front-clip harness by the door' }),
      T('route', 'Usual route', { ph: 'Loop around Oak Park' }),
      A('avoid', 'Avoid / watch for', { ph: 'Reactive to bikes and other dogs' })
    ]},
    { id: 'potty', title: 'Potty breaks', catTitle: 'Litter box', fields: [
      T('freq', 'How often', { ph: 'Every 4–5 hours' }),
      T('where', 'Where', { ph: 'Back yard, side gate locked' }),
      T('cleanup', 'Cleanup', { ph: 'Bags in the drawer by the door' }),
      A('notes', 'Signals & accidents', { ph: 'Sits by the door when she needs out' })
    ]},
    { id: 'habitat', title: 'Habitat & enclosure', fields: [
      T('setup', 'Enclosure', { ph: '40 gal tank in the office' }),
      T('climate', 'Temperature / lighting', { ph: 'Basking lamp on 8 am–8 pm' }),
      T('cleaning', 'Cleaning', { ph: 'Spot clean daily, water every other day' }),
      A('notes', 'Habitat notes', { ph: 'Keep lid latched' })
    ]},
    { id: 'behavior', title: 'Behavior & personality', fields: [
      A('personality', 'Personality', { ph: 'Friendly, loves belly rubs, a little shy at first' }),
      T('fears', 'Fears & triggers', { ph: 'Thunder, vacuum' }),
      T('hiding', 'Hiding spots', { ph: 'Under the guest bed' }),
      T('escape', 'Escape risk', { ph: 'Will dart out the front door' }),
      T('others', 'With other pets / people', { ph: 'Fine with cats, nervous with kids' }),
      T('commands', 'Commands they know', { ph: 'Sit, wait, leave it' }),
      T('rules', 'House rules', { ph: 'Not allowed on the couch' })
    ]},
    { id: 'sleep', title: 'Sleep & crate', fields: [
      T('bedtime', 'Bedtime', { ph: '10 pm' }),
      T('where', 'Sleeps where', { ph: 'Crate in the bedroom' }),
      T('comfort', 'Comfort items', { ph: 'Blue blanket, radio on low' }),
      A('notes', 'Routine notes', { ph: 'Gets a last potty break and one treat' })
    ]},
    { id: 'health', title: 'Health & allergies', fields: [
      T('conditions', 'Conditions', { ph: 'Mild arthritis' }),
      T('allergies', 'Allergies', { ph: 'Chicken, flea meds with permethrin' }),
      A('normal', 'What’s normal for them', { ph: 'Snores loudly; sometimes skips breakfast' }),
      A('warning', 'Call me or the vet if…', { ph: 'Not eating 24 hrs, vomiting more than twice, limping' })
    ]},
    { id: 'grooming', title: 'Grooming', fields: [
      T('brushing', 'Brushing', { ph: 'Every other day' }),
      T('teeth', 'Teeth', { ph: 'Dental chew nightly' }),
      T('bath', 'Bathing / wiping paws', { ph: 'Wipe paws after rainy walks' }),
      T('other', 'Other', { ph: 'Ear drops on Sunday' })
    ]},
    { id: 'play', title: 'Play & comfort', fields: [
      T('toys', 'Favorite toys / games', { ph: 'Squeaky duck, fetch' }),
      T('loves', 'Loves', { ph: 'Chin scratches, window watching' }),
      T('dislikes', 'Dislikes', { ph: 'Being picked up' }),
      A('calm', 'How to calm them', { ph: 'Sit with her and talk softly' })
    ]},
    { id: 'petvet', title: 'Vet (if different)', fields: [
      T('clinic', 'Clinic'), T('phone', 'Phone', { inputType: 'tel' }),
      T('address', 'Address', { full: true }), T('insurance', 'Pet insurance / policy #', { full: true })
    ]},
    { id: 'custom', title: 'Custom details', list: 'items', itemLabel: 'detail', itemFields: [
      T('label', 'Label', { ph: 'Mail-carrier barking' }),
      A('value', 'Details', { ph: 'Close the front blinds at 2 pm' })
    ]}
  ];
  const SECTION_BY_ID = Object.fromEntries(PET_SECTIONS.map(s => [s.id, s]));

  const PRESETS = {
    Dog: ['feeding', 'potty', 'walks', 'behavior', 'sleep', 'health', 'play'],
    Cat: ['feeding', 'potty', 'behavior', 'sleep', 'health', 'play'],
    Horse: ['feeding', 'habitat', 'behavior', 'health', 'grooming'],
    default: ['feeding', 'habitat', 'behavior', 'health']
  };

  const HOUSE_SECTIONS = [
    { id: 'emergency', title: 'Emergency contacts', list: 'items', itemLabel: 'contact', itemFields: [
      T('name', 'Name', { ph: 'Dana Reyes' }), T('relation', 'Relation', { ph: 'Neighbor, has a spare key' }),
      T('phone', 'Phone', { inputType: 'tel', ph: '(555) 201-4410' })
    ]},
    { id: 'vet', title: 'Veterinarian', fields: [
      T('clinic', 'Regular vet', { ph: 'Maple Street Animal Clinic' }), T('phone', 'Phone', { inputType: 'tel' }),
      T('address', 'Address', { full: true }),
      T('erClinic', '24-hour emergency vet'), T('erPhone', 'ER phone', { inputType: 'tel' }),
      T('erAddress', 'ER address', { full: true }),
      A('authorization', 'Treatment authorization', { ph: 'Approve care up to $800 without reaching me; card on file' })
    ]},
    { id: 'schedule', title: 'Daily routine', list: 'items', itemLabel: 'routine step', itemFields: [
      T('time', 'Time', { ph: '7:00 am' }), T('task', 'What to do', { ph: 'Breakfast for both, meds for Biscuit', full: true })
    ]},
    { id: 'home', title: 'Home info', fields: [
      T('entry', 'Keys / entry', { ph: 'Lockbox code 4821' }), T('alarm', 'Alarm', { ph: 'Code 1357, panel by garage' }),
      T('wifi', 'Wi‑Fi name'), T('wifiPass', 'Wi‑Fi password'),
      T('thermostat', 'Thermostat', { ph: 'Keep at 72°F' }), T('trash', 'Trash / mail', { ph: 'Trash out Tuesday night' }),
      T('offlimits', 'Off-limits areas', { ph: 'Keep office door closed', full: true }),
      A('notes', 'Other home notes', { ph: 'Water the porch plants on Thursday' })
    ]},
    { id: 'supplies', title: 'Where things are', fields: [
      T('food', 'Food & treats', { ph: 'Pantry, bottom shelf' }), T('meds', 'Medications', { ph: 'Kitchen cabinet left of sink' }),
      T('leashes', 'Leashes & carriers', { ph: 'Hooks by the back door' }), T('cleaning', 'Cleaning supplies', { ph: 'Under the sink' }),
      T('firstaid', 'First aid kit', { ph: 'Hall closet' }), T('extra', 'Other', { ph: 'Extra litter in garage' })
    ]},
    { id: 'notes', title: 'Notes for the sitter', fields: [
      A('text', 'Message', { ph: 'Thank you for taking care of our crew. Text a photo each evening if you can.' })
    ]},
    { id: 'log', title: 'Daily care log (printable)', fields: [] }
  ];
  const HOUSE_BY_ID = Object.fromEntries(HOUSE_SECTIONS.map(s => [s.id, s]));

  // ---------- State ----------
  const STORE_KEY = 'pet-sitter-sheet-v1';
  const uid = () => Math.random().toString(36).slice(2, 9);

  function emptySection(def) {
    if (def.list) return { items: [] };
    return {};
  }

  function newPet(species = 'Dog') {
    const pet = {
      id: uid(), name: '', species, breed: '', age: '', sex: '', weight: '', color: '', microchip: '', photo: '',
      sections: (PRESETS[species] || PRESETS.default).slice()
    };
    PET_SECTIONS.forEach(s => { pet[s.id] = emptySection(s); });
    return pet;
  }

  function defaultState() {
    const st = {
      v: 1,
      options: { title: '', newPagePerPet: false, showPhotos: true, includeBlankLines: false },
      trip: { owners: '', phone: '', email: '', address: '', away: '', start: '', end: '', sitter: '', sitterPhone: '' },
      houseOn: ['emergency', 'vet', 'schedule', 'home', 'supplies', 'notes'],
      pets: [newPet('Dog')]
    };
    HOUSE_SECTIONS.forEach(s => { st[s.id] = emptySection(s); });
    st.emergency.items.push({});
    return st;
  }

  function normalize(st) {
    const base = defaultState();
    const out = Object.assign({}, base, st);
    out.options = Object.assign({}, base.options, st.options || {});
    out.trip = Object.assign({}, base.trip, st.trip || {});
    HOUSE_SECTIONS.forEach(s => { if (!out[s.id] || typeof out[s.id] !== 'object') out[s.id] = emptySection(s); if (s.list && !Array.isArray(out[s.id].items)) out[s.id].items = []; });
    if (!Array.isArray(out.houseOn)) out.houseOn = base.houseOn;
    if (!Array.isArray(out.pets)) out.pets = [];
    out.pets = out.pets.map(p => {
      const np = Object.assign(newPet(p.species || 'Dog'), p);
      if (!Array.isArray(np.sections)) np.sections = (PRESETS[np.species] || PRESETS.default).slice();
      PET_SECTIONS.forEach(s => { if (!np[s.id] || typeof np[s.id] !== 'object') np[s.id] = emptySection(s); if (s.list && !Array.isArray(np[s.id].items)) np[s.id].items = []; });
      if (!np.id) np.id = uid();
      return np;
    });
    return out;
  }

  // Data stays in this browser tab; use "Save to file" to keep a copy.
  function save() {}

  let state = defaultState();
  const openPanels = new Set(['trip', 'pet:' + (state.pets[0] && state.pets[0].id)]);

  // ---------- Helpers ----------
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const multi = s => esc(s).replace(/\n/g, '<br>');
  const has = v => v != null && String(v).trim() !== '';
  const anyFilled = obj => obj && Object.keys(obj).some(k => k !== 'items' && has(obj[k]));
  const itemFilled = it => it && Object.values(it).some(has);

  function getPath(path) { return path.split('.').reduce((o, k) => (o == null ? o : o[k]), state); }
  function setPath(path, val) {
    const keys = path.split('.');
    let o = state;
    for (let i = 0; i < keys.length - 1; i++) { if (o[keys[i]] == null) o[keys[i]] = {}; o = o[keys[i]]; }
    o[keys[keys.length - 1]] = val;
  }

  function parseDate(s) { if (!s) return null; const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); }
  const fmt = (d, opts) => d.toLocaleDateString('en-US', opts);
  function tripRange() {
    const a = parseDate(state.trip.start), b = parseDate(state.trip.end);
    if (a && b) {
      const sameYear = a.getFullYear() === b.getFullYear();
      return fmt(a, { month: 'short', day: 'numeric', year: sameYear ? undefined : 'numeric' }) + ' – ' + fmt(b, { month: 'short', day: 'numeric', year: 'numeric' });
    }
    if (a) return 'From ' + fmt(a, { month: 'short', day: 'numeric', year: 'numeric' });
    if (b) return 'Until ' + fmt(b, { month: 'short', day: 'numeric', year: 'numeric' });
    return '';
  }
  const sectionTitle = (def, pet) => (def.catTitle && pet && pet.species === 'Cat') ? def.catTitle : def.title;
  const petName = (p, i) => has(p.name) ? p.name : 'Pet ' + (i + 1);

  const chev = '<svg class="chev" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>';

  // ---------- Builder rendering ----------
  function fieldHTML(f, path, value) {
    const id = 'f_' + path.replace(/[^a-z0-9]/gi, '_');
    const full = f.full ? ' full' : '';
    const ph = f.ph ? ` placeholder="${esc(f.ph)}"` : '';
    let control;
    if (f.type === 'textarea') control = `<textarea id="${id}" data-bind="${path}"${ph}>${esc(value)}</textarea>`;
    else if (f.type === 'select') control = `<select id="${id}" data-bind="${path}">${f.options.map(o => `<option${o === value ? ' selected' : ''}>${esc(o)}</option>`).join('')}</select>`;
    else control = `<input id="${id}" type="${f.inputType || 'text'}" data-bind="${path}" value="${esc(value)}"${ph}>`;
    return `<div class="field${full}"><label for="${id}">${esc(f.label)}</label>${control}</div>`;
  }

  function sectionFieldsHTML(def, basePath, data) {
    if (def.list) {
      const items = data.items || [];
      const rows = items.map((it, i) => `
        <div class="list-item">
          <button class="btn link danger small remove" type="button" data-action="remove-item" data-path="${basePath}.items" data-index="${i}" aria-label="Remove ${def.itemLabel}">Remove</button>
          <div class="grid">${def.itemFields.map(f => fieldHTML(f, `${basePath}.items.${i}.${f.key}`, it[f.key])).join('')}</div>
        </div>`).join('');
      return `${rows}<div class="row-actions"><button class="btn dashed small" type="button" data-action="add-item" data-path="${basePath}.items">+ Add ${def.itemLabel}</button></div>`;
    }
    if (!def.fields.length) return '';
    return `<div class="grid">${def.fields.map(f => fieldHTML(f, `${basePath}.${f.key}`, data[f.key])).join('')}</div>`;
  }

  function panel(key, summary, body, cls = 'card') {
    return `<details class="${cls}" data-panel="${key}"${openPanels.has(key) ? ' open' : ''}><summary>${summary}${chev}</summary>${body}</details>`;
  }

  function renderBuilder() {
    const b = document.getElementById('builder');
    const s = state;
    let html = '';

    html += `<div class="group-label">Trip & contacts</div>`;
    const tripFields = [
      T('owners', 'Pet parent name(s)', { ph: 'Jordan & Sam Ellis' }), T('phone', 'Your phone', { inputType: 'tel', ph: '(555) 318-2290' }),
      T('email', 'Your email', { inputType: 'email' }), T('away', 'Where you’ll be', { ph: 'Denver, back Sunday night' }),
      T('start', 'Leaving', { inputType: 'date' }), T('end', 'Returning', { inputType: 'date' }),
      T('sitter', 'Sitter name', { ph: 'Taylor' }), T('sitterPhone', 'Sitter phone', { inputType: 'tel' }),
      T('address', 'Home address', { full: true, ph: '214 Willow Lane' })
    ];
    const tripMeta = [s.trip.owners, tripRange()].filter(has).join(' · ');
    html += panel('trip', `<span>Trip details</span><span class="meta">${esc(tripMeta)}</span>`,
      `<div class="card-body"><div class="grid">${tripFields.map(f => fieldHTML(f, 'trip.' + f.key, s.trip[f.key])).join('')}</div></div>`);

    html += `<div class="group-label">Pets</div>`;
    s.pets.forEach((p, i) => {
      const thumb = p.photo ? `<img class="pet-thumb" src="${p.photo}" alt="">` : `<span class="pet-thumb">${esc((p.name || '?').slice(0, 1).toUpperCase())}</span>`;
      const meta = [p.species, p.breed].filter(has).join(' · ');
      const base = `pets.${i}`;
      const basics = [
        T('name', 'Name', { ph: 'Biscuit' }),
        { key: 'species', label: 'Type of pet', type: 'select', options: SPECIES },
        T('breed', 'Breed', { ph: 'Golden retriever mix' }), T('age', 'Age', { ph: '6 years' }),
        { key: 'sex', label: 'Sex', type: 'select', options: ['', 'Female (spayed)', 'Female', 'Male (neutered)', 'Male'] },
        T('weight', 'Weight', { ph: '58 lb' }), T('color', 'Color / markings', { ph: 'Cream, white chest' }),
        T('microchip', 'Microchip #', { ph: '985112003456789' })
      ];
      const chips = PET_SECTIONS.map(def => {
        const on = p.sections.includes(def.id);
        return `<button type="button" class="chip" aria-pressed="${on}" data-action="toggle-pet-section" data-pet="${i}" data-section="${def.id}">${esc(sectionTitle(def, p))}</button>`;
      }).join('');
      const subs = PET_SECTIONS.filter(def => p.sections.includes(def.id)).map(def => {
        const key = `pet:${p.id}:${def.id}`;
        return panel(key, `<span>${esc(sectionTitle(def, p))}</span>`, `<div class="inner">${sectionFieldsHTML(def, `${base}.${def.id}`, p[def.id])}</div>`, 'subsec');
      }).join('');
      const body = `<div class="card-body">
        <div class="grid">${basics.map(f => fieldHTML(f, `${base}.${f.key}`, p[f.key])).join('')}
          <div class="field full"><label>Photo</label><div class="photo-field">
            ${p.photo ? `<img src="${p.photo}" alt="${esc(p.name)} photo">` : ''}
            <label class="btn small" style="margin:0">${p.photo ? 'Change photo' : 'Add photo'}<input type="file" accept="image/*" hidden data-photo="${i}"></label>
            ${p.photo ? `<button class="btn link small" type="button" data-action="remove-photo" data-pet="${i}">Remove</button>` : ''}
          </div></div>
        </div>
        <p class="chip-help">Choose the details ${has(p.name) ? esc(p.name) : 'this pet'} needs. Blank fields are left off the sheet.</p>
        <div class="chips">${chips}</div>
        ${subs}
        <div class="row-actions">
          <button class="btn link small" type="button" data-action="dup-pet" data-pet="${i}">Duplicate pet</button>
          <button class="btn link danger small" type="button" data-action="remove-pet" data-pet="${i}">Remove pet</button>
        </div>
      </div>`;
      html += panel('pet:' + p.id, `${thumb}<span>${esc(petName(p, i))}</span><span class="meta">${esc(meta)}</span>`, body);
    });
    html += `<button class="btn dashed" type="button" data-action="add-pet">+ Add another pet</button>`;

    html += `<div class="group-label">Household</div>`;
    html += `<div class="card" style="padding:12px 14px"><div style="font-weight:600">Include on the sheet</div><div class="chips">${HOUSE_SECTIONS.map(def =>
      `<button type="button" class="chip" aria-pressed="${s.houseOn.includes(def.id)}" data-action="toggle-house" data-section="${def.id}">${esc(def.title)}</button>`).join('')}</div></div>`;
    HOUSE_SECTIONS.filter(def => s.houseOn.includes(def.id)).forEach(def => {
      let body = sectionFieldsHTML(def, def.id, s[def.id]);
      if (def.id === 'log') body = `<p class="hint" style="margin-top:12px">Adds a check-off grid for each day of the trip with a column per pet. Set your trip dates above to fill in the days.</p>`;
      html += panel('house:' + def.id, `<span>${esc(def.title)}</span>`, `<div class="card-body">${body}</div>`);
    });

    html += `<div class="group-label">Sheet options</div>`;
    html += `<div class="card" style="padding:12px 14px">
      <div class="grid" style="margin-top:0">${fieldHTML(T('title', 'Sheet title', { full: true, ph: 'Care guide for Biscuit & Miso' }), 'options.title', s.options.title)}</div>
      <label class="check"><input type="checkbox" data-bind-check="options.showPhotos"${s.options.showPhotos ? ' checked' : ''}> Show pet photos</label>
      <label class="check"><input type="checkbox" data-bind-check="options.newPagePerPet"${s.options.newPagePerPet ? ' checked' : ''}> Start each pet on a new printed page</label>
      <label class="check"><input type="checkbox" data-bind-check="options.includeBlankLines"${s.options.includeBlankLines ? ' checked' : ''}> Add blank lines for the sitter’s notes</label>
      <div class="row-actions"><span class="hint">Nothing is uploaded. Use “Save to file” to keep a copy.</span><button class="btn link danger small" type="button" data-action="reset">Start over</button></div>
    </div>`;

    b.innerHTML = html;
  }

  // ---------- Sheet rendering ----------
  function dl(def, data, pet) {
    const rows = def.fields.filter(f => has(data[f.key]))
      .map(f => `<div class="kv${f.type === 'textarea' ? ' wide' : ''}"><dt>${esc(f.label)}</dt><dd>${multi(data[f.key])}</dd></div>`).join('');
    return rows ? `<div class="sec"><h4>${esc(sectionTitle(def, pet))}</h4><dl>${rows}</dl></div>` : '';
  }

  function renderPetSections(p) {
    return PET_SECTIONS.filter(def => p.sections.includes(def.id)).map(def => {
      const data = p[def.id] || {};
      if (def.id === 'meds') {
        const items = (data.items || []).filter(itemFilled);
        if (!items.length) return '';
        return `<div class="sec"><h4>Medications</h4><table class="tbl"><thead><tr><th>Medication</th><th>Dose</th><th>When</th><th>How to give</th></tr></thead><tbody>${
          items.map(it => `<tr><td><strong>${esc(it.name)}</strong>${has(it.notes) ? `<div class="note">${multi(it.notes)}</div>` : ''}</td><td>${esc(it.dose)}</td><td>${esc(it.when)}</td><td>${esc(it.how)}</td></tr>`).join('')
        }</tbody></table></div>`;
      }
      if (def.id === 'custom') {
        const items = (data.items || []).filter(itemFilled);
        if (!items.length) return '';
        return `<div class="sec"><h4>More about ${esc(p.name || 'this pet')}</h4><dl>${items.map(it => `<div class="kv wide"><dt>${esc(it.label || 'Note')}</dt><dd>${multi(it.value)}</dd></div>`).join('')}</dl></div>`;
      }
      return dl(def, data, p);
    }).join('');
  }

  function alertsFor(p) {
    const a = [];
    if (p.sections.includes('health')) {
      if (has(p.health.allergies)) a.push('Allergies: ' + p.health.allergies);
      if (has(p.health.conditions)) a.push(p.health.conditions);
    }
    if (p.sections.includes('meds')) {
      const n = (p.meds.items || []).filter(itemFilled).length;
      if (n) a.push(n === 1 ? 'Takes 1 medication' : `Takes ${n} medications`);
    }
    if (p.sections.includes('behavior') && has(p.behavior.escape)) a.push('Escape risk');
    if (p.sections.includes('feeding') && has(p.feeding.avoid)) a.push('Never feed: ' + p.feeding.avoid);
    return a;
  }

  function logColumns(p) {
    const c = [];
    if (p.sections.includes('feeding')) c.push('Fed');
    if (p.sections.includes('meds') && (p.meds.items || []).some(itemFilled)) c.push('Meds');
    if (p.sections.includes('walks')) c.push('Walk');
    if (p.sections.includes('potty')) c.push(p.species === 'Cat' ? 'Litter' : 'Potty');
    if (p.sections.includes('habitat')) c.push('Habitat');
    if (!c.length) c.push('Checked');
    return c;
  }

  function renderSheet() {
    const s = state, t = s.trip;
    const pets = s.pets;
    const names = pets.map((p, i) => petName(p, i));
    const title = has(s.options.title) ? s.options.title : (pets.some(p => has(p.name)) ? 'Care guide for ' + joinNames(pets.filter(p => has(p.name)).map(p => p.name)) : 'Pet Sitter Sheet');
    const range = tripRange();

    let h = `<article class="pss">`;
    h += `<header class="pss-head"><div class="pss-titlerow"><img class="pss-paw" src="${SHEET_PAW}" width="48" height="48" alt=""><div><div class="pss-kicker">Pet sitter sheet${range ? ' · ' + esc(range) : ''}</div><h2>${esc(title)}</h2></div></div>
      <div class="pss-contacts">
        ${has(t.owners) || has(t.phone) ? `<div><span>Pet parent${/&|,| and /i.test(t.owners) ? 's' : ''}</span><strong>${esc(t.owners)}</strong>${has(t.phone) ? ` <a href="tel:${esc(t.phone)}">${esc(t.phone)}</a>` : ''}${has(t.email) ? `<em>${esc(t.email)}</em>` : ''}</div>` : ''}
        ${has(t.away) ? `<div><span>Where we’ll be</span><strong>${esc(t.away)}</strong></div>` : ''}
        ${has(t.sitter) || has(t.sitterPhone) ? `<div><span>Sitter</span><strong>${esc(t.sitter)}</strong>${has(t.sitterPhone) ? ` ${esc(t.sitterPhone)}` : ''}</div>` : ''}
        ${has(t.address) ? `<div><span>Address</span><strong>${esc(t.address)}</strong></div>` : ''}
      </div></header>`;

    // At a glance
    if (pets.length) {
      h += `<section class="pss-glance">${pets.map((p, i) => {
        const al = alertsFor(p);
        const img = s.options.showPhotos && p.photo ? `<img src="${p.photo}" alt="">` : `<span class="ph">${esc(names[i].slice(0, 1).toUpperCase())}</span>`;
        const meta = [p.species, p.breed, p.age, p.weight].filter(has).map(esc).join(' · ');
        return `<div class="g-pet">${img}<div><strong>${esc(names[i])}</strong><div class="meta">${meta}</div>${al.length ? `<ul class="alerts">${al.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}</div></div>`;
      }).join('')}</section>`;
    }

    // Routine
    if (s.houseOn.includes('schedule')) {
      const items = s.schedule.items.filter(itemFilled);
      if (items.length) h += `<section class="pss-block"><h3>Daily routine</h3><table class="tbl routine"><tbody>${items.map(it => `<tr><td class="time">${esc(it.time)}</td><td>${multi(it.task)}</td><td class="box"></td></tr>`).join('')}</tbody></table></section>`;
    }

    // Pets
    pets.forEach((p, i) => {
      const facts = [['Type', p.species], ['Breed', p.breed], ['Age', p.age], ['Sex', p.sex], ['Weight', p.weight], ['Color', p.color], ['Microchip', p.microchip]].filter(x => has(x[1]));
      const secs = renderPetSections(p);
      const img = s.options.showPhotos && p.photo ? `<img class="pet-photo" src="${p.photo}" alt="${esc(names[i])}">` : '';
      h += `<section class="pss-pet${s.options.newPagePerPet ? ' newpage' : ''}">
        <div class="pet-head">${img}<div><h3>${esc(names[i])}</h3>${facts.length ? `<div class="facts">${facts.map(f => `<span><em>${f[0]}</em> ${esc(f[1])}</span>`).join('')}</div>` : ''}</div></div>
        ${secs || '<p class="empty">Add details in the builder and they’ll show here.</p>'}
      </section>`;
    });

    // Household
    let house = '';
    if (s.houseOn.includes('emergency')) {
      const items = s.emergency.items.filter(itemFilled);
      if (items.length) house += `<div class="sec"><h4>Emergency contacts</h4><table class="tbl"><tbody>${items.map(it => `<tr><td><strong>${esc(it.name)}</strong></td><td>${esc(it.relation)}</td><td class="nowrap">${esc(it.phone)}</td></tr>`).join('')}</tbody></table></div>`;
    }
    if (s.houseOn.includes('vet') && anyFilled(s.vet)) {
      const v = s.vet;
      house += `<div class="sec"><h4>Veterinarian</h4><div class="vet-grid">
        ${has(v.clinic) || has(v.phone) || has(v.address) ? `<div><span class="lbl">Regular vet</span><strong>${esc(v.clinic)}</strong><div>${esc(v.phone)}</div><div class="muted">${esc(v.address)}</div></div>` : ''}
        ${has(v.erClinic) || has(v.erPhone) || has(v.erAddress) ? `<div class="er"><span class="lbl">24-hour emergency</span><strong>${esc(v.erClinic)}</strong><div>${esc(v.erPhone)}</div><div class="muted">${esc(v.erAddress)}</div></div>` : ''}
      </div>${has(v.authorization) ? `<p class="auth"><strong>Treatment authorization:</strong> ${multi(v.authorization)}</p>` : ''}</div>`;
    }
    // per-pet vets
    pets.forEach((p, i) => {
      if (p.sections.includes('petvet') && anyFilled(p.petvet)) {
        // shown inside pet section already
      }
    });
    if (s.houseOn.includes('home')) house += dl(HOUSE_BY_ID.home, s.home);
    if (s.houseOn.includes('supplies')) house += dl(HOUSE_BY_ID.supplies, s.supplies);
    if (house) h += `<section class="pss-block house"><h3>Household</h3>${house}</section>`;

    if (s.houseOn.includes('notes') && has(s.notes.text)) h += `<section class="pss-block note-block"><h3>A note for you</h3><p>${multi(s.notes.text)}</p></section>`;

    if (s.houseOn.includes('log') && pets.length) {
      const days = [];
      const a = parseDate(t.start), b = parseDate(t.end);
      if (a && b && b >= a) { for (let d = new Date(a); d <= b && days.length < 31; d.setDate(d.getDate() + 1)) days.push(fmt(d, { weekday: 'short', month: 'short', day: 'numeric' })); }
      while (days.length < 7) days.push('');
      h += `<section class="pss-block log newpage-soft"><h3>Daily care log</h3><table class="tbl logtbl"><thead><tr><th>Day</th>${pets.map((p, i) => `<th>${esc(names[i])}</th>`).join('')}<th>Notes</th></tr></thead><tbody>${
        days.map(d => `<tr><td class="nowrap">${esc(d)}</td>${pets.map(p => `<td>${logColumns(p).map(c => `<span class="tick">☐ ${c}</span>`).join('')}</td>`).join('')}<td class="notes"></td></tr>`).join('')
      }</tbody></table></section>`;
    }

    if (s.options.includeBlankLines) h += `<section class="pss-block"><h3>Sitter’s notes</h3><div class="lines">${'<div></div>'.repeat(8)}</div></section>`;

    h += `<footer class="pss-foot">
      <div class="pf-cta">
        <a class="pf-qr-link" href="${PAWFOLIO_URL}" target="_blank" rel="noopener" aria-label="Open Pawfolio">${PAWFOLIO_QR}</a>
        <div class="pf-copy">
          <strong>Wouldn’t it be easier to just text it?</strong>
          <p>Text this sheet to your sitter with Pawfolio Free — feeding, meds and tap-to-call vet numbers for every pet. No account and no ads.</p>
          <a class="pf-link" href="${PAWFOLIO_URL}" target="_blank" rel="noopener">Get Pawfolio free at cleartrackapps.com/pawfolio</a>
        </div>
      </div>
      <div class="pss-prepared">Prepared ${fmt(new Date(), { month: 'long', day: 'numeric', year: 'numeric' })}${has(t.phone) ? ' · Questions? Call ' + esc(t.phone) : ''}</div>
    </footer>`;
    h += `</article>`;
    return { html: h, title };
  }

  function joinNames(list) {
    if (list.length <= 1) return list.join('');
    if (list.length === 2) return list.join(' & ');
    return list.slice(0, -1).join(', ') + ' & ' + list[list.length - 1];
  }

  const SHEET_PAW = 'data:image/png;base64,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NVwoEER6RiY4yYO0ODUKpqSi46YLHQEgTLUsPyuFKDL8AVJQSTPLPxeHr1nMGdmhX7+y6SpTYuS78r2JAXCcGLR2U81jzk5t23vv196sqTmUp7nVcDwlyTBZkgI433hWmTn3h7S56SLcwxJWra1evmXfax/gLu2cHXY0NDDlWxwCsVqtxOJ0ktUNDYrNZiN3Zm1sfCUcevVPFYaUHN/KdT/5bHvVipenTo77LWEyXH0Dwfa2VnVqRha1zCgGr+LZlastSlHBZNJ96Tj63H4yFJRJUbYREqNob++UqTEras6etel3fz785l3UjnxXrjehAI7P+NHqAa36oNows3TkhC7O4I1K3iwqDU4LMxUb9noi7pFIe86Mn62WjbtbLJYG4nA4mK22lpEHELzVaqVOZy0Zq9QxP/dvfWGHMV67pvFScP2jC9LK1QJbJMVk9H3RtJKjAIn5oOUYWq/fhFagckG6hviDkqwSiKrJZWp889wXFZCDFGDMah3dll57n3rehAA4dlhjgTBmpfttqVkv4tmul3ptuepA04GYIlVSY/7m2jcOvkVsthAeUMDf5BsAWCwWcsn+16cln/upg/84tXh8te9au2qHFIkla41pN/LStHN7rp5an6API8Jp0dZxGyZjQltIZ3l+75H3TtpsIPeD5z3Uxu4kUOrMY0nVj88b3PLzDUvHrssJ8IYAQBdjms2L5jY/84il8e0OprZaQa1W0NHN9f/JwPZu27N83SNFZ7cumf3pzurn9+w9xOK/78IgEwYeY8RmsxHYbCDrfvrW4EgILLb02VuG8zG73a48iH7xv1KhLdV70qISjbz+7g7P+N5ltY7OTy3O1WSN3S4zAJTXQI4GKSFEubtd/H8YIdi5/plFL67fY57opPq2no+/eq24V5U+ePs3wznrGDp4YaoAAAAASUVORK5CYII=';
  const PAWFOLIO_URL = 'https://cleartrackapps.com/go/pawfolio-sitter-generator/';
  const PAWFOLIO_QR = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 35 35" class="pf-qr" role="img" aria-label="QR code for cleartrackapps.com/pawfolio"><path class="qrline" stroke="#26251f" d="M1 1.5h7m1 0h2m3 0h3m6 0h2m2 0h7m-33 1h1m5 0h1m2 0h3m1 0h2m1 0h1m2 0h3m2 0h1m1 0h1m5 0h1m-33 1h1m1 0h3m1 0h1m2 0h1m4 0h1m2 0h1m3 0h2m3 0h1m1 0h3m1 0h1m-33 1h1m1 0h3m1 0h1m1 0h1m1 0h1m1 0h1m3 0h1m1 0h1m1 0h1m1 0h3m1 0h1m1 0h3m1 0h1m-33 1h1m1 0h3m1 0h1m1 0h3m1 0h1m3 0h1m1 0h1m4 0h1m2 0h1m1 0h3m1 0h1m-33 1h1m5 0h1m1 0h2m1 0h1m3 0h1m1 0h3m2 0h1m3 0h1m5 0h1m-33 1h7m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h7m-25 1h2m4 0h1m2 0h2m2 0h4m-25 1h1m3 0h1m1 0h3m1 0h1m1 0h1m2 0h1m1 0h3m1 0h2m2 0h5m2 0h1m-29 1h2m1 0h1m2 0h1m4 0h4m2 0h3m1 0h1m3 0h3m-31 1h1m2 0h1m1 0h1m1 0h2m1 0h5m2 0h1m2 0h1m1 0h4m2 0h1m1 0h1m-32 1h2m2 0h2m2 0h2m1 0h1m1 0h1m3 0h2m2 0h1m1 0h1m1 0h1m5 0h2m-32 1h2m2 0h9m2 0h2m1 0h4m1 0h1m1 0h1m1 0h2m2 0h1m-33 1h1m1 0h1m1 0h2m2 0h1m1 0h1m2 0h2m2 0h1m5 0h1m5 0h2m-30 1h2m2 0h2m1 0h1m1 0h1m2 0h1m1 0h1m2 0h1m3 0h2m1 0h2m2 0h3m-31 1h3m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h3m1 0h1m1 0h6m-27 1h2m1 0h4m4 0h1m5 0h1m1 0h1m1 0h2m1 0h1m1 0h1m1 0h1m2 0h1m-32 1h2m2 0h2m5 0h2m2 0h2m1 0h1m4 0h1m1 0h1m3 0h2m-29 1h1m3 0h7m2 0h1m4 0h1m2 0h2m2 0h1m1 0h1m1 0h1m-32 1h3m1 0h2m2 0h5m4 0h1m3 0h1m1 0h5m3 0h1m-29 1h2m1 0h6m1 0h3m1 0h3m1 0h2m3 0h1m1 0h2m1 0h2m-33 1h2m3 0h1m1 0h1m1 0h1m2 0h1m3 0h1m1 0h1m4 0h1m1 0h1m1 0h1m1 0h1m1 0h1m-28 1h1m1 0h1m2 0h3m1 0h2m1 0h1m3 0h4m4 0h1m1 0h2m-30 1h4m1 0h1m1 0h1m1 0h2m1 0h1m2 0h2m1 0h2m1 0h5m-28 1h2m1 0h1m2 0h2m4 0h1m1 0h2m1 0h1m1 0h4m1 0h5m2 0h1m-24 1h2m1 0h1m2 0h2m1 0h2m5 0h1m3 0h1m1 0h2m-32 1h7m1 0h6m1 0h1m2 0h1m1 0h2m2 0h1m1 0h1m1 0h2m1 0h1m-32 1h1m5 0h1m4 0h2m2 0h1m1 0h3m1 0h1m2 0h1m3 0h1m-29 1h1m1 0h3m1 0h1m1 0h5m1 0h2m2 0h1m1 0h3m1 0h6m1 0h2m-33 1h1m1 0h3m1 0h1m4 0h3m3 0h2m5 0h1m1 0h4m-30 1h1m1 0h3m1 0h1m5 0h5m1 0h1m3 0h1m1 0h1m1 0h4m-30 1h1m5 0h1m8 0h7m2 0h1m1 0h1m-27 1h7m1 0h1m4 0h1m3 0h1m2 0h5m1 0h1m5 0h1"/></svg>';

  const SHEET_CSS = `
.pss{font-family:'General Sans','Inter',system-ui,sans-serif;color:#26251f;font-size:13.5px;line-height:1.45;padding:40px 44px 28px}
.pss h2,.pss h3{font-family:'Erode',Georgia,serif;font-weight:600;margin:0;color:#1f2b23}
.pss-head{border-bottom:2px solid #4f6b58;padding-bottom:16px;margin-bottom:18px}
.pss-kicker{text-transform:uppercase;letter-spacing:.09em;font-size:11.5px;color:#4f6b58;font-weight:600}
.pss-head h2{font-size:30px;line-height:1.15;margin-top:4px}
.pss-titlerow{display:flex;align-items:center;gap:14px}
.pss-paw{width:48px;height:48px;flex:none;object-fit:contain;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pss-contacts{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px 20px;margin-top:14px}
.pss-contacts div{font-size:13px}
.pss-contacts span,.pss .lbl{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.07em;color:#7a7468;font-weight:600}
.pss-contacts a{color:inherit;text-decoration:none}
.pss-contacts em{display:block;font-style:normal;color:#6c675d}
.pss-glance{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin-bottom:20px}
.g-pet{display:flex;gap:12px;align-items:flex-start;background:#f3f6f2;border:1px solid #dde6de;border-radius:10px;padding:10px 12px;break-inside:avoid}
.g-pet img,.g-pet .ph{width:52px;height:52px;border-radius:50%;object-fit:cover;flex:none}
.g-pet .ph{display:grid;place-items:center;background:#dfe8e0;color:#4f6b58;font-weight:600;font-size:18px}
.g-pet strong{font-size:15px}
.g-pet .meta{color:#6c675d;font-size:12.5px}
.alerts{list-style:none;margin:6px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:4px}
.alerts li{background:#f6e7e2;color:#7d3427;border-radius:999px;padding:1px 8px;font-size:11.5px;font-weight:500}
.pss-block,.pss-pet{margin-bottom:20px}
.pss-block h3,.pss-pet h3{font-size:21px;margin-bottom:8px}
.pss-pet{border-top:1px solid #e3ddd2;padding-top:16px}
.pet-head{display:flex;gap:14px;align-items:center;margin-bottom:10px}
.pet-photo{width:76px;height:76px;border-radius:12px;object-fit:cover;flex:none}
.facts{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12.5px}
.facts em{font-style:normal;color:#7a7468}
.sec{margin-top:12px;break-inside:avoid}
.sec h4{font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:#4f6b58;margin:0 0 6px;font-weight:600}
.sec dl{margin:0;display:grid;grid-template-columns:1fr 1fr;gap:6px 18px}
.kv{display:grid;grid-template-columns:minmax(96px,38%) 1fr;gap:8px;padding:4px 0;border-bottom:1px dotted #e3ddd2}
.kv.wide{grid-column:1/-1;grid-template-columns:minmax(96px,19%) 1fr}
.kv dt{color:#7a7468;font-size:12.5px}
.kv dd{margin:0}
.tbl{width:100%;border-collapse:collapse;font-size:13px}
.tbl th{text-align:left;font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:#7a7468;font-weight:600;border-bottom:1px solid #d6cfc2;padding:5px 8px}
.tbl td{border-bottom:1px solid #ebe6dc;padding:6px 8px;vertical-align:top}
.tbl .note{color:#6c675d;font-size:12px;margin-top:2px}
.routine .time{white-space:nowrap;font-weight:600;width:90px;color:#1f2b23}
.routine .box{width:22px}
.routine .box::after{content:"";display:block;width:13px;height:13px;border:1.5px solid #a39c8f;border-radius:3px}
.nowrap{white-space:nowrap}
.vet-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.vet-grid > div{border:1px solid #e3ddd2;border-radius:8px;padding:8px 10px}
.vet-grid .er{border-color:#e7c9c0;background:#fbf3f0}
.muted{color:#6c675d;font-size:12.5px}
.auth{margin:8px 0 0;font-size:13px}
.note-block p{margin:0;background:#f7f4ee;border-radius:8px;padding:12px 14px}
.logtbl td{height:34px}
.logtbl .tick{display:inline-block;margin-right:8px;font-size:12px;white-space:nowrap}
.logtbl .notes{width:28%}
.lines div{border-bottom:1px solid #d6cfc2;height:28px}
.empty{color:#9a9488;font-style:italic}
.pss-foot{margin-top:22px;padding-top:14px;border-top:1px solid #e3ddd2;break-inside:avoid}
.pf-cta{display:flex;gap:14px;align-items:center;background:#f3f6f2;border:1px solid #dde6de;border-radius:10px;padding:12px 14px}
.pf-qr-link{flex:none;display:block;width:72px;height:72px;background:#fff;border-radius:6px;padding:3px}
.pf-qr{width:100%;height:100%;display:block}
.pf-copy strong{display:block;font-size:14px;color:#1f2b23}
.pf-copy p{margin:2px 0 4px;font-size:12.5px;color:#4a463e}
.pf-link{font-size:12.5px;font-weight:600;color:#3f5a48;text-decoration:underline;text-underline-offset:2px}
.pss-prepared{margin-top:10px;color:#9a9488;font-size:11.5px}
@media (max-width:640px){.pss{padding:22px 18px}.pss-head h2{font-size:24px}.pss-paw{width:40px;height:40px}.sec dl{grid-template-columns:1fr}.kv,.kv.wide{grid-template-columns:110px 1fr}.vet-grid{grid-template-columns:1fr}.logtbl{font-size:11.5px}.logtbl .tick{display:block}}
@media print{.pss{padding:0;font-size:12.5px}.pss-pet.newpage{break-before:page}.log{break-before:page}.g-pet,.sec,tr{break-inside:avoid}.pss h3,.sec h4{break-after:avoid}a{color:inherit}}
`;

  let previewTimer;
  function renderPreview(now) {
    clearTimeout(previewTimer);
    const run = () => { document.getElementById('sheet').innerHTML = renderSheet().html; };
    if (now) run(); else previewTimer = setTimeout(run, 120);
  }

  function refreshAll() { renderBuilder(); renderPreview(true); save(); }

  // ---------- Example ----------
  function exampleState() {
    const st = defaultState();
    const today = new Date(); const s0 = new Date(today); s0.setDate(today.getDate() + 7); const e0 = new Date(s0); e0.setDate(s0.getDate() + 4);
    const iso = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    Object.assign(st.trip, { owners: 'Jordan & Sam Ellis', phone: '(555) 318-2290', email: 'ellis.family@example.com', away: 'Asheville, NC — Harbor Inn', start: iso(s0), end: iso(e0), sitter: 'Taylor Brooks', sitterPhone: '(555) 640-1187', address: '214 Willow Lane' });
    st.houseOn = ['emergency', 'vet', 'schedule', 'home', 'supplies', 'notes', 'log'];
    st.emergency.items = [{ name: 'Dana Reyes', relation: 'Neighbor, has a spare key', phone: '(555) 201-4410' }, { name: 'Chris Ellis', relation: 'Brother, 15 min away', phone: '(555) 778-0932' }];
    Object.assign(st.vet, { clinic: 'Maple Street Animal Clinic', phone: '(555) 410-2200', address: '88 Maple St, Suite B', erClinic: 'Lakeside 24-Hour Pet ER', erPhone: '(555) 410-9911', erAddress: '1200 Lakeside Pkwy', authorization: 'Approve treatment up to $800 without reaching us. Card is on file at both clinics.' });
    st.schedule.items = [{ time: '7:00 am', task: 'Potty break for Biscuit, breakfast for both, Biscuit’s Apoquel' }, { time: '12:30 pm', task: 'Midday walk (20 min), refresh water' }, { time: '6:00 pm', task: 'Dinner for both, scoop litter' }, { time: '9:30 pm', task: 'Last potty break, Biscuit to crate with blue blanket' }];
    Object.assign(st.home, { entry: 'Lockbox on back gate, code 4821', alarm: 'Code 1357, panel by garage door', wifi: 'EllisHome', wifiPass: 'willow-lane-214', thermostat: 'Leave at 72°F', trash: 'Trash out Tuesday night; mail on the counter', offlimits: 'Keep office door closed (Miso likes the cords)' });
    Object.assign(st.supplies, { food: 'Pantry, bottom shelf', meds: 'Cabinet left of the sink', leashes: 'Hooks by the back door', cleaning: 'Under the kitchen sink', firstaid: 'Hall closet, top shelf', extra: 'Extra litter in the garage' });
    st.notes.text = 'Thank you so much for watching our crew. A photo each evening would make our day. Help yourself to anything in the fridge.';
    const d = newPet('Dog');
    Object.assign(d, { name: 'Biscuit', breed: 'Golden retriever mix', age: '6 years', sex: 'Male (neutered)', weight: '58 lb', color: 'Cream, white chest', microchip: '985112003456789' });
    d.sections = ['feeding', 'meds', 'potty', 'walks', 'behavior', 'sleep', 'health', 'play'];
    Object.assign(d.feeding, { food: 'Purina Pro Plan salmon & rice, dry', amount: '1½ cups', times: '7 am and 6 pm', treats: '2 dental chews a day', avoid: 'Chicken, grapes, table food' });
    d.meds.items = [{ name: 'Apoquel', dose: '16 mg, 1 tablet', when: '7 am with breakfast', how: 'Wrap in a pill pocket', notes: 'If he skips breakfast, still give it with a spoon of food and text us.' }];
    Object.assign(d.potty, { freq: 'Every 4–5 hours', where: 'Back yard; check the side gate is latched', cleanup: 'Bags in the basket by the door' });
    Object.assign(d.walks, { times: 'Midday', length: '20 minutes', gear: 'Front-clip harness on the hook', avoid: 'Pulls toward squirrels; avoid the dog park' });
    Object.assign(d.behavior, { personality: 'Big goofball, loves everyone, leans on your legs for pets.', fears: 'Thunder and fireworks', escape: 'Will dart out the front door, use the back door' });
    Object.assign(d.sleep, { bedtime: '9:30 pm', where: 'Crate in the bedroom', comfort: 'Blue blanket, radio on low' });
    Object.assign(d.health, { allergies: 'Chicken', warning: 'Not eating for 24 hrs, vomiting more than twice, or limping' });
    Object.assign(d.play, { toys: 'Squeaky duck, tug rope', calm: 'Sit with him in the hallway during storms' });
    const c = newPet('Cat');
    Object.assign(c, { name: 'Miso', breed: 'Domestic shorthair', age: '3 years', sex: 'Female (spayed)', weight: '9 lb', color: 'Orange tabby' });
    c.sections = ['feeding', 'potty', 'behavior', 'health', 'custom'];
    Object.assign(c.feeding, { food: 'Fancy Feast pâté + Blue Buffalo dry', amount: '½ can wet, ¼ cup dry', times: '7 am and 6 pm', water: 'Fountain in the laundry room, top off daily' });
    Object.assign(c.potty, { freq: 'Scoop once a day', where: 'Laundry room', cleanup: 'Scoop and bags on the shelf above' });
    Object.assign(c.behavior, { personality: 'Shy for the first day, then very cuddly.', hiding: 'Under the guest bed or behind the dryer', others: 'Gets along with Biscuit' });
    Object.assign(c.health, { normal: 'Occasional hairball is normal.', warning: 'No litter use for a day or straining in the box' });
    c.custom.items = [{ label: 'Window bird show', value: 'Open the living room blinds in the morning, she watches the feeder for hours.' }];
    st.pets = [d, c];
    st.options.title = 'Care guide for Biscuit & Miso';
    return st;
  }

  // ---------- Modal / toast ----------
  function confirmDialog(title, body, okText = 'OK') {
    return new Promise(resolve => {
      const m = document.getElementById('modal');
      document.getElementById('modalTitle').textContent = title;
      document.getElementById('modalBody').textContent = body;
      const ok = document.getElementById('modalOk'), cancel = document.getElementById('modalCancel');
      ok.textContent = okText;
      m.hidden = false; ok.focus();
      const done = v => { m.hidden = true; ok.onclick = cancel.onclick = null; m.onclick = null; document.removeEventListener('keydown', onKey); resolve(v); };
      const onKey = e => { if (e.key === 'Escape') done(false); };
      document.addEventListener('keydown', onKey);
      ok.onclick = () => done(true); cancel.onclick = () => done(false);
      m.onclick = e => { if (e.target === m) done(false); };
    });
  }
  let toastTimer;
  function toast(msg) { const t = document.getElementById('toast'); t.textContent = msg; t.classList.add('show'); clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove('show'), 2400); }

  function downloadBlob(content, name, type) {
    const blob = new Blob([content], { type });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  }
  const slug = s => (s || 'pet-sitter-sheet').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60) || 'pet-sitter-sheet';

  // ---------- Photo resize ----------
  function readPhoto(file) {
    return new Promise((resolve, reject) => {
      const r = new FileReader();
      r.onload = () => {
        const img = new Image();
        img.onload = () => {
          const max = 480, scale = Math.min(1, max / Math.max(img.width, img.height));
          const c = document.createElement('canvas'); c.width = Math.round(img.width * scale); c.height = Math.round(img.height * scale);
          c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
          try { resolve(c.toDataURL('image/jpeg', 0.82)); } catch (e) { resolve(r.result); }
        };
        img.onerror = reject; img.src = r.result;
      };
      r.onerror = reject; r.readAsDataURL(file);
    });
  }

  // ---------- Events ----------
  function init() {
    const st = document.createElement('style'); st.id = 'sheet-css'; st.textContent = SHEET_CSS; document.head.appendChild(st);
    const builder = document.getElementById('builder');

    builder.addEventListener('input', e => {
      const el = e.target;
      if (el.dataset.bind) {
        setPath(el.dataset.bind, el.value);
        if (/^pets\.\d+\.species$/.test(el.dataset.bind)) {
          const i = +el.dataset.bind.split('.')[1]; const p = state.pets[i];
          const filled = PET_SECTIONS.some(def => def.list ? (p[def.id].items || []).some(itemFilled) : anyFilled(p[def.id]));
          if (!filled) p.sections = (PRESETS[p.species] || PRESETS.default).slice();
          refreshAll(); return;
        }
        // live-update summary labels without full rebuild
        const m = el.dataset.bind.match(/^pets\.(\d+)\.(name|breed)$/);
        if (m) { const i = +m[1]; const p = state.pets[i]; const sum = builder.querySelector(`[data-panel="pet:${p.id}"] > summary`); if (sum) { const spans = sum.querySelectorAll(':scope > span:not(.pet-thumb)'); if (spans[0]) spans[0].textContent = petName(p, i); if (spans[1]) spans[1].textContent = [p.species, p.breed].filter(has).join(' · '); } }
        renderPreview(); save();
      } else if (el.dataset.bindCheck) {
        setPath(el.dataset.bindCheck, el.checked); renderPreview(true); save();
      }
    });
    builder.addEventListener('change', async e => {
      const el = e.target;
      if (el.dataset.bindCheck) { setPath(el.dataset.bindCheck, el.checked); renderPreview(true); save(); }
      if (el.dataset.photo != null && el.files && el.files[0]) {
        try { state.pets[+el.dataset.photo].photo = await readPhoto(el.files[0]); refreshAll(); }
        catch (err) { toast('That photo couldn’t be read. Try a JPG or PNG.'); }
      }
    });
    builder.addEventListener('toggle', e => {
      const d = e.target; if (!d.dataset || !d.dataset.panel) return;
      if (d.open) openPanels.add(d.dataset.panel); else openPanels.delete(d.dataset.panel);
    }, true);

    document.addEventListener('click', async e => {
      const btn = e.target.closest('[data-action],[data-tab]');
      if (!btn) return;
      if (btn.dataset.tab) {
        document.querySelectorAll('.tabs button').forEach(b => b.setAttribute('aria-selected', String(b === btn)));
        document.querySelector('.layout').dataset.view = btn.dataset.tab;
        if (btn.dataset.tab === 'preview') renderPreview(true);
        window.scrollTo({ top: 0 });
        return;
      }
      const a = btn.dataset.action;
      const pi = btn.dataset.pet != null ? +btn.dataset.pet : null;
      if (a === 'toggle-pet-section') {
        const p = state.pets[pi], id = btn.dataset.section, idx = p.sections.indexOf(id);
        if (idx >= 0) p.sections.splice(idx, 1);
        else {
          p.sections.push(id); p.sections.sort((x, y) => PET_SECTIONS.findIndex(s => s.id === x) - PET_SECTIONS.findIndex(s => s.id === y));
          openPanels.add(`pet:${p.id}:${id}`);
          const def = SECTION_BY_ID[id]; if (def.list && !p[id].items.length) p[id].items.push({});
        }
        refreshAll();
      } else if (a === 'toggle-house') {
        const id = btn.dataset.section, idx = state.houseOn.indexOf(id);
        if (idx >= 0) state.houseOn.splice(idx, 1);
        else { state.houseOn.push(id); state.houseOn.sort((x, y) => HOUSE_SECTIONS.findIndex(s => s.id === x) - HOUSE_SECTIONS.findIndex(s => s.id === y)); openPanels.add('house:' + id); const def = HOUSE_BY_ID[id]; if (def.list && !state[id].items.length) state[id].items.push({}); }
        refreshAll();
      } else if (a === 'add-item') {
        getPath(btn.dataset.path).push({}); refreshAll();
        const inputs = builder.querySelectorAll(`[data-bind^="${btn.dataset.path}."]`); if (inputs.length) { const last = getPath(btn.dataset.path).length - 1; const f = builder.querySelector(`[data-bind^="${btn.dataset.path}.${last}."]`); if (f) f.focus(); }
      } else if (a === 'remove-item') {
        getPath(btn.dataset.path).splice(+btn.dataset.index, 1); refreshAll();
      } else if (a === 'add-pet') {
        const p = newPet('Dog'); state.pets.push(p); openPanels.add('pet:' + p.id); refreshAll();
        const f = builder.querySelector(`[data-bind="pets.${state.pets.length - 1}.name"]`); if (f) { f.focus(); f.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
      } else if (a === 'dup-pet') {
        const copy = JSON.parse(JSON.stringify(state.pets[pi])); copy.id = uid(); copy.name = ''; copy.photo = ''; copy.microchip = '';
        state.pets.splice(pi + 1, 0, copy); openPanels.add('pet:' + copy.id); refreshAll(); toast('Pet duplicated. Add a name for the copy.');
      } else if (a === 'remove-pet') {
        const p = state.pets[pi];
        if (await confirmDialog(`Remove ${petName(p, pi)}?`, 'Their details will be removed from this sheet.', 'Remove')) { state.pets.splice(pi, 1); refreshAll(); }
      } else if (a === 'remove-photo') {
        state.pets[pi].photo = ''; refreshAll();
      } else if (a === 'reset') {
        if (await confirmDialog('Start over?', 'This clears every field. Save to a file first if you want to keep it.', 'Clear everything')) { state = defaultState(); openPanels.clear(); openPanels.add('trip'); openPanels.add('pet:' + state.pets[0].id); refreshAll(); }
      } else if (a === 'example') {
        const hasData = state.pets.some(p => has(p.name)) || anyFilled(state.trip);
        if (!hasData || await confirmDialog('Load the example?', 'This replaces what you’ve entered with a sample household (Biscuit the dog and Miso the cat).', 'Load example')) {
          state = exampleState(); openPanels.clear(); openPanels.add('pet:' + state.pets[0].id); refreshAll(); toast('Example loaded');
        }
      } else if (a === 'print') {
        renderPreview(true);
        try { window.print(); } catch (err) { toast('Printing is blocked here. Use “Download sheet” and print that file.'); }
      } else if (a === 'download') {
        const { html, title } = renderSheet();
        const doc = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${esc(title)}</title><link href="https://api.fontshare.com/v2/css?f[]=erode@500,600,700&display=swap" rel="stylesheet"><link href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600&display=swap" rel="stylesheet"><style>body{margin:0;background:#f5f2ec}.wrap{max-width:816px;margin:24px auto;background:#fff;box-shadow:0 2px 14px rgba(0,0,0,.06)}.printbar{max-width:816px;margin:16px auto 0;text-align:right;font-family:system-ui,sans-serif}.printbar button{background:#4f6b58;color:#fff;border:0;border-radius:999px;padding:8px 16px;font-size:14px;cursor:pointer}@media print{body{background:#fff}.wrap{margin:0;box-shadow:none;max-width:none}.printbar{display:none}@page{margin:.45in}}${SHEET_CSS}</style></head><body><div class="printbar"><button onclick="window.print()">Print / Save as PDF</button></div><div class="wrap">${html}</div></body></html>`;
        downloadBlob(doc, slug(title) + '.html', 'text/html');
        toast('Sheet downloaded. Open it to print or text it to your sitter.');
      } else if (a === 'save-file') {
        downloadBlob(JSON.stringify(state, null, 2), slug(renderSheet().title) + '.petsheet.json', 'application/json');
        toast('Saved. Use “Open saved” to load it again.');
      } else if (a === 'open-file') {
        document.getElementById('importFile').click();
      }
    });

    document.getElementById('importFile').addEventListener('change', e => {
      const f = e.target.files && e.target.files[0]; if (!f) return;
      const r = new FileReader();
      r.onload = () => {
        try { state = normalize(JSON.parse(r.result)); openPanels.clear(); openPanels.add('trip'); refreshAll(); toast('Sheet opened'); }
        catch (err) { toast('That file isn’t a saved pet sheet.'); }
        e.target.value = '';
      };
      r.readAsText(f);
    });

    window.addEventListener('beforeunload', e => {
      if (state.pets.some(p => has(p.name)) || anyFilled(state.trip)) { e.preventDefault(); e.returnValue = ''; }
    });
    refreshAll();
  }

  document.addEventListener('DOMContentLoaded', init);
})();
