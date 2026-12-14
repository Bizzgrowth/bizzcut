// On-screen words that are narrative (not product UI) come from here, so ?lang=es renders the Spanish cut.
// Product UI labels (Scope of Work, Verified, sheet numbers…) stay in English in both versions — the product is English.
export const LANG = new URLSearchParams(globalThis.location?.search ?? '').get('lang') === 'es' ? 'es' : 'en';
const S = {
  en: { tagline1: 'Read every sheet.', tagline2: 'Prove every line.', evidence: 'Evidence, not truth', checksChecker: 'The engine checks the checker' },
  es: { tagline1: 'Lee cada hoja.', tagline2: 'Prueba cada línea.', evidence: 'Evidencia, no verdad', checksChecker: 'El motor revisa al revisor' },
};
export const T = key => S[LANG][key] ?? S.en[key] ?? key;
