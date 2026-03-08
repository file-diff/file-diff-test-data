const tasks = [
  { label: "render preview", done: true },
  { label: "compare versions", done: false },
  { label: "share summary", done: true },
];

export function summarizeTasks() {
  return `Layer 1: ${tasks.filter(task => task.done).length}/${tasks.length} complete`;
}

console.log("lista_de_tareas_1_2", summarizeTasks());
