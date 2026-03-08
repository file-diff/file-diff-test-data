const tasks = [
  { label: "render preview", done: true },
  { label: "compare versions", done: false },
  { label: "share summary", done: true },
];

export function summarizeTasks() {
  return `Layer 3: ${tasks.filter(task => task.done).length}/${tasks.length} complete`;
}

console.log("próximos_passos_3_2", summarizeTasks());
