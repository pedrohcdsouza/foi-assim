export const Enfeite = ({ largura = 200 }: { largura?: number }) => (
  <svg viewBox="0 0 220 18" width={largura} aria-hidden="true" fill="none" stroke="#e9b071" strokeWidth="1.5">
    <path d="M0 9H84M136 9H220M92 9C100 0 120 0 128 9 120 18 100 18 92 9Z" /><circle cx="110" cy="9" r="3.4" fill="#e9b071" stroke="none" />
  </svg>
);

export const Selo = () => (
  <svg viewBox="0 0 96 96" aria-hidden="true">
    <defs><radialGradient id="cera" cx=".35" cy=".28" r=".85"><stop offset="0" stopColor="#d8525a" /><stop offset=".5" stopColor="#97202f" /><stop offset="1" stopColor="#5a0f1c" /></radialGradient></defs>
    <circle cx="48" cy="48" r="45" fill="none" stroke="#e9b071" strokeOpacity=".35" strokeWidth="3" />
    <path fill="url(#cera)" d="M48 9C58 7 64 14 71 17 80 21 87 29 85 39 84 47 89 52 86 61 83 71 74 73 68 80 61 88 51 85 44 86 34 88 27 81 21 75 13 68 10 61 11 51 12 42 8 36 13 27 18 18 27 19 34 13 39 9 43 10 48 9Z" />
    <circle cx="48" cy="48" r="27" fill="none" stroke="#4a0a16" strokeWidth="3" /><circle cx="48" cy="49.5" r="27" fill="none" stroke="#e87a7c" strokeOpacity=".55" strokeWidth="1.2" />
    <path fill="none" stroke="#4a0a16" strokeWidth="3.4" d="M29 48C36 36 60 36 67 48 60 60 36 60 29 48Z" /><circle cx="48" cy="48" r="6.5" fill="#4a0a16" />
  </svg>
);

export const Vela = ({ acesa }: { acesa: boolean }) => (
  <svg viewBox="0 0 44 58" aria-hidden="true">
    {acesa && <g className="chama"><circle cx="22" cy="17" r="17" fill="#ff9a3c" opacity=".2" /><circle cx="22" cy="17" r="11" fill="#ffb867" opacity=".32" />
      <path d="M22 4C28 12 30 18 22 25 14 18 16 12 22 4Z" fill="#ffb14e" /><path d="M22 13C25 17 25 21 22 24 19 21 19 17 22 13Z" fill="#fff2cf" /></g>}
    <path d="M22 23V29" stroke="#e9b071" strokeWidth="1.6" /><path d="M16 30C18 27 26 27 28 30V50H16Z" fill={acesa ? "#fbe3c2" : "#7f9aa0"} />
    <path d="M16 30C15 36 19 37 18 42V50H16Z" fill="#fff" opacity=".35" /><path d="M10 50H34L30 55H14Z" fill="#c98a4e" />
  </svg>
);

export const AltoFalante = ({ ligado }: { ligado: boolean }) => (
  <svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M4 9.5V14.5H7.5L12 18.5V5.5L7.5 9.5Z" fill="currentColor" />{ligado ? <path d="M15.2 9C16.8 10.6 16.8 13.4 15.2 15M17.8 6.6C20.8 9.6 20.8 14.4 17.8 17.4" /> : <path d="M16 9.5L21 14.5M21 9.5L16 14.5" />}
  </svg>
);

const Canto = () => <svg viewBox="0 0 44 44" aria-hidden="true" fill="none" stroke="#e9b071" strokeWidth="1.6"><path d="M7 35C21 35 35 21 35 7M7 25C15 25 25 15 25 7" /></svg>;
export const Moldura = () => <div className="moldura" aria-hidden="true"><i /><Canto /><Canto /><Canto /><Canto /></div>;

export const Google = () => (
  <svg viewBox="0 0 48 48" width="24" height="24" aria-hidden="true">
    <path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z" /><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z" />
    <path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z" /><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z" />
  </svg>
);

export const inicial = (nome: string) => [...nome.trim()][0]?.toLocaleUpperCase("pt-BR") ?? "?";
