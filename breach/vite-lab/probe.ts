type ProbeState = Readonly<{ build: string; ready: boolean }>;
const state: ProbeState = {build: 'B297', ready: true};
const status = document.querySelector<HTMLParagraphElement>('#probe');
if (!status) throw new Error('Missing probe status');
status.textContent = state.ready ? 'Vite TypeScript ready' : 'Vite unavailable';
status.dataset.build = state.build;

export {};
