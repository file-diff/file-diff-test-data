const tasks = [
  { label: "render preview", done: true },
  { label: "compare versions", done: false },
  { label: "share summary", done: true },
];

export function summarizeTasks() {
  return `Layer 2: ${tasks.filter(task => task.done).length}/${tasks.length} complete`;
}

console.log("rapport_annuel_2_2", summarizeTasks());
