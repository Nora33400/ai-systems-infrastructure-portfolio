import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import {catalog, geometry, demux, allowWrite, snapshot, restore, burstPlan} from "./core.mjs";
const approved = {CT:true,IC:true,OC:true,UC:true};
test("413 unique fictional entries, deterministic JSON catalog", async () => {
  const data = catalog();
  assert.equal(new Set(data.map(x => x.id)).size,413);
  assert.ok(data.every(x => x.status === "fictional"));
  assert.deepEqual(JSON.parse(await readFile(new URL("./catalog.json",import.meta.url),"utf8")),data);
});
test("four layers have 259 nodes, valid parents and bounded radius", () => {
  const nodes = geometry();
  assert.equal(nodes.length,259);
  assert.ok(nodes.slice(1).every(n => n.parent < n.id && n.radius > 0));
  assert.throws(() => geometry({layers:6}),RangeError);
});
test("NOX denies every missing channel and nonboolean approval", () => {
  assert.equal(allowWrite(approved),true);
  for (const key of Object.keys(approved)) {
    assert.equal(allowWrite({...approved,[key]:false}),false);
    assert.equal(allowWrite({...approved,[key]:"true"}),false);
  }
  assert.equal(allowWrite(null),false);
  assert.equal(allowWrite(Object.create(approved)),false);
  assert.equal(Object.keys(demux({...approved,extra:true})).length,4);
});
test("STASE restores independent data and rejects corrupt or unauthorized snapshots", async () => {
  const source = {value:1};
  const saved = await snapshot(source);
  source.value = 2;
  assert.deepEqual(await restore(saved,approved),{value:1});
  await assert.rejects(restore(saved,{}),/denied/);
  await assert.rejects(restore({...saved,text:'{"value":3}'},approved),/checksum/);
});
test("712 iterations are planned, never marked executed", () => {
  const plan = burstPlan();
  assert.equal(plan.length,45);
  assert.equal(plan.at(-1).end,712);
  assert.ok(plan.every(x => x.status === "planned"));
  assert.equal(plan.reduce((n,x)=>n+x.end-x.start+1,0),712);
});
