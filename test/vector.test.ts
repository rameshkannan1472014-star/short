import { Vector } from '../src/vector';

describe('Vector', () => {
  test('default construction', () => {
    const v = new Vector();
    expect(v.x).toBe(0);
    expect(v.y).toBe(0);
  });

  test('parameterized construction', () => {
    const v = new Vector(3, 4);
    expect(v.x).toBe(3);
    expect(v.y).toBe(4);
    expect(v.magnitude()).toBeCloseTo(5);
  });

  test('addition', () => {
    const a = new Vector(1, 2);
    const b = new Vector(3, 4);
    const c = a.add(b);
    expect(c.equals(new Vector(4, 6))).toBe(true);
  });

  test('subtraction', () => {
    const a = new Vector(5, 7);
    const b = new Vector(2, 3);
    const c = a.subtract(b);
    expect(c.equals(new Vector(3, 4))).toBe(true);
  });

  test('scaling', () => {
    const v = new Vector(2, -3);
    const scaled = v.scale(2);
    expect(scaled.equals(new Vector(4, -6))).toBe(true);
  });
});
