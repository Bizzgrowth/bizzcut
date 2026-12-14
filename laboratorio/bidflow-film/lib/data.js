// Demo-safe content shown in the product UI. The drawings are real (with neutral title blocks);
// names of the project, client and companies below are invented for the film.

export const REQ = {
  project: 'Office fit-out — 4th floor',
  client: 'Northline Builders',
  company: 'Atlas Interiors',
  address: 'New York, NY',
  files: [
    { name: 'Office_FitOut_ID_Set.pdf', sheets: 14, mb: 7.6 },
    { name: 'Base_Building_Arch_Set.pdf', sheets: 49, mb: 48.5 },
  ],
  sheets: 63, received: 'Today, 8:42 AM', due: 'Fri 5:00 PM',
};

// rooms on ID-103 (furniture plan), traced in PDF points. Plan scale 1/4" = 1'-0" → 18 pt per foot.
export const PT_PER_FT = 18;
export const areaSF = pts => {
  let a = 0; for (let i = 0; i < pts.length; i++) { const [x1, y1] = pts[i], [x2, y2] = pts[(i + 1) % pts.length]; a += x1 * y2 - x2 * y1; }
  return Math.round(Math.abs(a / 2) / (PT_PER_FT * PT_PER_FT));
};
const R = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
export const ROOMS = [
  { name: 'CONFERENCE ROOM', pts: [[930, 691], [1452, 691], [1477, 716], [1477, 1008], [1452, 1033], [930, 1033], [905, 1008], [905, 716]] },
  { name: 'KITCHEN', pts: R(395, 965, 670, 1225) },
  { name: 'PRINCIPAL OFFICE', pts: R(1656, 257, 1928, 505) },
  { name: 'PRINCIPAL OFFICE', pts: R(1685, 687, 1922, 1037) },
  { name: 'PRINCIPAL OFFICE', pts: R(1685, 1218, 1922, 1477) },
  { name: 'OPEN DESK AREA', pts: R(775, 237, 1030, 492) },
  { name: 'OPEN DESK AREA', pts: [[778, 1173], [1672, 1173], [1672, 1328], [1384, 1328], [1384, 1357], [1047, 1357], [1047, 1480], [778, 1480]] },
  { name: 'OFFICE 1', pts: R(1033, 237, 1190, 367) },
  { name: 'OFFICE 2', pts: R(1033, 373, 1190, 503) },
  { name: 'OFFICE 3', pts: R(398, 237, 579, 347) },
  { name: 'OFFICE 4', pts: R(590, 237, 749, 347) },
  { name: 'OFFICE 5', pts: R(398, 644, 579, 765) },
  { name: 'OFFICE 6', pts: R(590, 644, 722, 765) },
  { name: 'OFFICE 7', pts: R(1050, 1357, 1277, 1480) },
  { name: 'SERVER', pts: R(389, 778, 771, 953) },
  { name: 'WC', pts: R(544, 1270, 654, 1477) },
  { name: 'STAIRS', pts: R(1209, 237, 1404, 373) },
  { name: 'STAIRS', pts: R(1384, 1328, 1672, 1484) },
].map(r => ({ ...r, sf: areaSF(r.pts), c: r.pts.reduce((a, p) => [a[0] + p[0] / r.pts.length, a[1] + p[1] / r.pts.length], [0, 0]) }));

// millwork runs on ID-103 (pt): polyline + depth
export const MILLWORK = [
  { name: 'Kitchen base cabinets', pts: [[395, 975], [670, 975]], d: 26 },
  { name: 'Conference storage wall', pts: [[1452, 739], [1452, 972]], d: 30 },
  { name: 'Server room cabinets', pts: [[544, 790], [765, 790]], d: 24 },
  { name: 'WC vanity', pts: [[548, 1281], [652, 1281]], d: 22 },
].map(m => ({ ...m, lf: Math.round(Math.hypot(m.pts[1][0] - m.pts[0][0], m.pts[1][1] - m.pts[0][1]) / PT_PER_FT) }));

// windows along the east façade of ID-103 (pt)
export const WINDOWS = [[1960, 520, 1960, 610], [1960, 640, 1960, 760], [1960, 790, 1960, 905], [1960, 1150, 1960, 1260], [1960, 1290, 1960, 1400], [358, 435, 358, 545], [358, 605, 358, 740], [358, 1040, 358, 1150]];

// the Scope of Work (millwork + doors), built from what the sheets print
export const SOW = [
  { zone: 'ENTRANCE', floor: '4TH FLOOR', items: [
    { n: 1, desc: 'Lacquered slat feature wall with walnut end panels', spec: ['LQ-1', 'W-2'], qty: 13, unit: 'LF', plan: 'ID-103', elev: 'ID-104', detail: 'ID-112', status: 'verified', chain: [1, 1, 1, 1, 1, 1] },
    { n: 2, desc: 'Reception desk, walnut with fluted glass front', spec: ['W-2', 'G-2'], qty: 1, unit: 'EA', plan: 'ID-103', elev: 'ID-104', status: 'review', chain: [1, 1, 1, 0, 1, 2], why: 'Elevation 5 sends the desk details to ID-113, which is the door schedule' },
  ] },
  { zone: 'CONFERENCE ROOM', floor: '4TH FLOOR', items: [
    { n: 3, desc: 'Walnut slat wall at conference room', spec: ['W-1'], qty: 31, unit: 'LF', plan: 'ID-103', elev: 'ID-105', status: 'verified', chain: [1, 1, 1, 1, 1, 1] },
    { n: 4, desc: 'Open storage wall with brass supports', spec: ['W-2', 'M-2'], qty: 13, unit: 'LF', plan: 'ID-103', elev: 'ID-109', status: 'verified', chain: [1, 1, 1, 1, 1, 1] },
  ] },
  { zone: 'KITCHEN', floor: '4TH FLOOR', items: [
    { n: 5, desc: 'Kitchen base and tall cabinets, matte lacquer', spec: ['L-K1'], qty: 15, unit: 'LF', plan: 'ID-103', elev: 'ID-106', status: 'verified', chain: [1, 1, 1, 1, 1, 1] },
    { n: 6, desc: 'Stone countertop and full-height backsplash', spec: ['ST-1'], qty: 92, unit: 'SF', plan: 'ID-103', elev: 'ID-106', status: 'review', chain: [1, 1, 1, 1, 0, 2], why: 'No elevation shows the backsplash height on the window wall' },
    { n: 7, desc: 'Dining table, stone top on blackened steel base', spec: ['ST-1', 'M-1'], qty: 1, unit: 'EA', plan: 'ID-103', elev: 'ID-107', status: 'verified', chain: [1, 1, 1, 1, 1, 1] },
  ] },
  { zone: 'PRINCIPAL OFFICES', floor: '4TH FLOOR', items: [
    { n: 8, desc: 'Walnut tambour wall at principal office', spec: ['W-1'], qty: 16, unit: 'LF', plan: 'ID-103', elev: 'ID-108', status: 'verified', chain: [1, 1, 1, 1, 1, 1] },
  ] },
  { zone: 'OPEN DESK AREA', floor: '4TH FLOOR', items: [
    { n: 9, desc: 'Felt acoustic wall panels', spec: ['T-4', 'F-2'], qty: 180, unit: 'SF', plan: 'ID-103', elev: 'ID-110', status: 'verified', chain: [1, 1, 1, 1, 1, 2] },
  ] },
  { zone: 'WC', floor: '4TH FLOOR', items: [
    { n: 10, desc: 'Vanity cabinet with solid-surface top', spec: ['L-B1', 'ST-2'], qty: 5, unit: 'LF', plan: 'ID-103', elev: 'ID-111', status: 'verified', chain: [1, 1, 1, 1, 1, 1] },
  ] },
];
export const CHAIN = ['Room', 'Element', 'Material', 'Sheet', 'Elevation', 'Qty'];

// doors from ID-113 (as printed)
export const DOORS = [
  ['D01', 'Principal office', 'Swing', 'Steel frame with glass'],
  ['D02', 'Conference room', 'Swing, pair', 'Steel frame with glass'],
  ['D03', 'Hallway', 'Frameless swing', 'Wood door, P-1'],
  ['D04', 'Hallway', 'Frameless swing', 'Wood door, W-2'],
  ['D05', 'Hallway', 'Frameless swing, pair', 'Wood door, W-2'],
  ['D06', 'Kitchen', 'Double pocket', 'Steel frame with glass'],
  ['D07', 'Hallway / restroom', 'Casement swing', 'Steel frame with glass'],
  ['D08', 'Hallway / storage', 'Casement, double swing', 'Wood door, W-2'],
  ['D09', 'Restroom', 'Frameless swing', 'Wood door, P-3'],
  ['D10', 'Open desk / office', 'Pocket', 'Steel frame with glass'],
];

// Finish schedule — Project Material Dictionary (as printed on ID-100)
export const FINISHES = [
  ['W-1', 'Wood slats wall @ principal office', 'Surfacing Solutions', 'Tambour profile 484-A', 'Walnut, natural'],
  ['W-2', 'Wood throughout office', 'GC', 'Walnut wood', 'Natural'],
  ['LQ-1', 'Lacquer @ reception and conference', 'Sherwin-Williams', 'SW 6055 Fiery Brown', 'Glossy'],
  ['ST-1', 'Counter @ kitchen, dining, backsplash', 'ABC Stone', 'Verde Alpi slab', 'Honed'],
  ['ST-2', 'Countertop @ WC', 'Corian', 'Laguna', 'Matte'],
  ['G-1', 'Glass @ open desk, offices', 'GC', 'Clear glass', '—'],
  ['G-2', 'Glass @ principal office', 'GC', 'Clear fluted glass', '—'],
  ['L-K1', 'Kitchen cabinets', 'GC', 'Lacquer, sample required', 'Matte'],
  ['L-B1', 'Bathroom cabinets', 'Benjamin Moore', 'OC-35 Spanish White', 'Eggshell'],
  ['M-1', 'Metal throughout', 'GC', 'Blackened steel', '—'],
  ['M-2', 'Metal supports @ conference, shelves', 'GC', 'Brushed brass', 'Brushed'],
  ['P-1', 'Walls and doors', 'Portola', 'Antique White', 'Limewash'],
  ['T-1', 'Floor through whole office', 'Highstile', 'Novara/Sabia 48"×48"', 'Natural'],
  ['T-4', 'Wall tiles @ open desk area', 'Inhabit', 'Acoustic felt panels', 'Oatmeal'],
  ['F-2', 'Fabric @ open desk', 'Inhabit', 'Flat felt', 'Oatmeal'],
  ['MP-1', 'Metal profile baseboard', 'Fry Reglet', 'Reveal base 5/8"', 'Bronze'],
];

// the inbox (other requests are invented)
export const INBOX = [
  { status: 'processing', company: 'Atlas Interiors', project: 'Office fit-out — 4th floor', client: 'Northline Builders', source: 'Email', type: 'Doors & Millwork', files: 2, received: '8:42 AM', next: 'Reading sheets' },
  { status: 'review', company: 'Atlas Interiors', project: 'Lobby renovation', client: 'Grandview Construction', source: 'Upload', type: 'Millwork', files: 3, received: '7:15 AM', next: 'Review 4 items' },
  { status: 'choose', company: 'Atlas Interiors', project: 'Restaurant build-out, ground floor', client: 'Harbor & Pike GC', source: 'Email', type: 'Unknown', files: 1, received: 'Yesterday', next: 'Choose scope' },
  { status: 'done', company: 'Atlas Interiors', project: 'Dental clinic, suite 210', client: 'Brightline Builders', source: 'Email', type: 'Doors & Millwork', files: 4, received: 'Yesterday', next: 'SOW ready' },
  { status: 'done', company: 'Atlas Interiors', project: 'Townhouse kitchen & baths', client: 'Kessler Homes', source: 'Upload', type: 'Millwork', files: 2, received: 'Mon', next: 'SOW ready' },
  { status: 'review', company: 'Atlas Interiors', project: 'Law office, 18th floor', client: 'Meridian Builders', source: 'Email', type: 'Doors', files: 6, received: 'Mon', next: 'Review 2 items' },
  { status: 'pending', company: 'Atlas Interiors', project: 'Retail space, Bleecker St', client: 'Stonebridge GC', source: 'Email', type: 'Unknown', files: 0, received: 'Mon', next: 'Waiting for drawings' },
  { status: 'done', company: 'Atlas Interiors', project: 'Hotel amenity floor', client: 'Crescent Construction', source: 'Email', type: 'Doors & Millwork', files: 5, received: 'Sun', next: 'SOW ready' },
  { status: 'done', company: 'Atlas Interiors', project: 'Co-working, levels 2–3', client: 'Northline Builders', source: 'Upload', type: 'Millwork', files: 2, received: 'Fri', next: 'SOW ready' },
  { status: 'error', company: 'Atlas Interiors', project: 'Bank branch refresh', client: 'Union Square GC', source: 'Email', type: 'Doors', files: 1, received: 'Fri', next: 'Password-protected PDF' },
  { status: 'done', company: 'Atlas Interiors', project: 'Medical office, 6th floor', client: 'Brightline Builders', source: 'Email', type: 'Doors & Millwork', files: 3, received: 'Thu', next: 'SOW ready' },
  { status: 'done', company: 'Atlas Interiors', project: 'Gallery storefront', client: 'Kessler Homes', source: 'Upload', type: 'Millwork', files: 1, received: 'Thu', next: 'SOW ready' },
];

export const STEPS = ['Downloading files', 'Preparing the drawings', 'Reading the sheets', 'Finding the zones', 'Extracting scope', 'Extracting doors', 'Checking against the drawings', 'Reading the finish schedule', 'Visual audit of the drawings', 'Final verification'];

export const CATEGORIES = ['Millwork & casework', 'Countertops', 'Finish carpentry & trim', 'Rough carpentry & blocking', 'Doors & frames', 'Door hardware', 'Windows, storefront & glazing', 'Flooring', 'Wall finishes & tile', 'Ceilings', 'Specialties', 'Appliances & equipment', 'Furnishings (FF&E)', 'Plumbing fixtures', 'Lighting', 'Electrical devices', 'HVAC terminals', 'Fire protection'];

export const OPEN_QUESTIONS = [
  { group: 'Document conflicts', q: 'ID-104 elevation 5 sends the reception desk details to ID-113 — ID-113 is the door schedule.' },
  { group: 'Flagged by the verification pass', q: 'Backsplash height on the kitchen window wall is not dimensioned.' },
  { group: 'Questions for the client', q: 'Confirm L-K1 lacquer colour — the schedule asks for a sample.' },
  { group: 'Site walkthrough', q: 'Existing beams at the entrance wall: verify clearance for the slat wall.' },
];

export const VERIFY = { verified: 86, links: [96, 94, 91, 100, 82, 74], lines: 38, doors: 21, codes: 30, zones: 9 };
