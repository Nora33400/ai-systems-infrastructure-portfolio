// Synthetic visualization only: no physical particle or material properties.
export const CHANNELS = Object.freeze(["CT", "IC", "OC", "UC"]);
export function catalog(count = 413) {
  if (!Number.isInteger(count) || count < 1 || count > 413) throw new RangeError("count");
  return Array.from({length: count}, (_, i) => ({
    id: "V-" + String(i + 1).padStart(3, "0"), index: i,
    scenario: 2859, status: "fictional", group: i % 7
  }));
}
export function geometry({layers = 4, scale = 0.4, angle = 128} = {}) {
  if (!Number.isInteger(layers) || layers < 1 || layers > 5 ||
      !Number.isFinite(scale) || scale < 0.2 || scale > 0.6 ||
      !Number.isFinite(angle)) throw new RangeError("geometry");
  const nodes = [{id: 0, parent: null, depth: 0, x: 0, y: 0, radius: 1}];
  for (let d = 1; d < layers; d++) {
    for (const p of nodes.filter(n => n.depth === d - 1)) {
      for (let j = 0; j < 6; j++) {
        const a = (angle % 360 + 60*j + 30*d)*Math.PI/180;
        nodes.push({id: nodes.length, parent: p.id, depth: d,
          x: p.x + 0.78*p.radius*Math.cos(a),
          y: p.y + 0.78*p.radius*Math.sin(a), radius: p.radius*scale});
      }
    }
  }
  return nodes;
}
// Explicit four-channel demultiplexing; no implicit approval.
export function demux(input) {
  return Object.freeze(Object.fromEntries(CHANNELS.map(k => [k,
    Object.hasOwn(input ?? {}, k) && input[k] === true])));
}
export function allowWrite(input) {
  const ctx = demux(input);
  return CHANNELS.every(k => ctx[k] === true);
}
// STASE: canonical byte snapshot with checksum, not a signature or durable storage.
async function digest(text) {
  const bytes = await globalThis.crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return Array.from(new Uint8Array(bytes), x => x.toString(16).padStart(2,"0")).join("");
}
export async function snapshot(data) {
  const text = JSON.stringify(data);
  if (typeof text !== "string") throw new TypeError("JSON snapshot required");
  return Object.freeze({text, checksum: await digest(text)});
}
export async function restore(saved, checks) {
  if (!allowWrite(checks)) throw new Error("NOX: denied");
  if (typeof saved?.text !== "string" || await digest(saved.text) !== saved.checksum)
    throw new Error("STASE: checksum mismatch");
  return JSON.parse(saved.text);
}
export function burstPlan(total = 712, batch = 16) {
  if (!Number.isInteger(total) || total < 1 || total > 712 ||
      !Number.isInteger(batch) || batch < 1 || batch > 64) throw new RangeError("batch");
  return Array.from({length: Math.ceil(total/batch)}, (_, i) => ({
    start: i*batch+1, end: Math.min(total,(i+1)*batch), status: "planned"
  }));
}
