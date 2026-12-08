type ProbeState = Readonly<{ build: string; ready: boolean }>;
declare const __BREACH_BUILD__: string;
const state: ProbeState = {build: __BREACH_BUILD__, ready: true};
const status = document.querySelector<HTMLParagraphElement>('#probe');
if (!status) throw new Error('Missing probe status');
status.textContent = state.ready ? 'Vite TypeScript ready' : 'Vite unavailable';
status.dataset.build = state.build;

export {};
