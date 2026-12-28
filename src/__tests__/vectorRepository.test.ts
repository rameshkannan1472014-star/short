import { VectorRepository } from '../repository/vectorRepository';
import { Vector } from '../models/vector';

describe('VectorRepository', () => {
  let repo: VectorRepository;
  const sample: Vector = { id: 'v1', values: [1, 2, 3] };

  beforeEach(() => {
    repo = new VectorRepository();
  });

  test('create stores a new vector', async () => {
    const created = await repo.create(sample);
    expect(created).toEqual(sample);
    const fetched = await repo.read(sample.id);
    expect(fetched).toEqual(sample);
  });

  test('create throws on duplicate id', async () => {
    await repo.create(sample);
    await expect(repo.create(sample)).rejects.toThrow('already exists');
  });

  test('update modifies an existing vector', async () => {
    await repo.create(sample);
    const updates = { values: [4, 5, 6] };
    const updated = await repo.update(sample.id, updates);
    expect(updated.values).toEqual(updates.values);
  });

  test('update throws when vector missing', async () => {
    await expect(repo.update('nonexistent', {})).rejects.toThrow('not found');
  });

  test('delete removes a vector', async () => {
    await repo.create(sample);
    const removed = await repo.delete(sample.id);
    expect(removed).toBe(true);
    const after = await repo.read(sample.id);
    expect(after).toBeUndefined();
  });

  test('list returns all vectors', async () => {
    const v2: Vector = { id: 'v2', values: [7, 8, 9] };
    await repo.create(sample);
    await repo.create(v2);
    const all = await repo.list();
    expect(all).toHaveLength(2);
    expect(all).toEqual(expect.arrayContaining([sample, v2]));
  });
});
