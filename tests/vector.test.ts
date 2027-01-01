import { Vector } from "../src";

describe('Vector class', () => {
  test('default construction creates zero vector', () => {
    const v = new Vector();
    expect(v.x).toBe(0);
    expect(v.y).toBe(0);
    expect(v.magnitude()).toBe(0);
  });

  test('magnitude calculation is correct', () => {
    const v = new Vector(3, 4);
    expect(v.magnitude()).toBeCloseTo(5);
  });

  test('addition returns correct vector', () => {
    const a = new Vector(1, 2);
    const b = new Vector(3, 4);
    const sum = a.add(b);
    expect(sum.x).toBe(4);
    expect(sum.y).toBe(6);
  });
});
