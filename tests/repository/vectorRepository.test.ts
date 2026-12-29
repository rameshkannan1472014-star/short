// tests/repository/vectorRepository.test.ts

import VectorRepository from '../../src/repository/vectorRepository';
import { DatabaseClient } from '../../src/utils/databaseClient';
import { Vector } from '../../src/models/vector';

// Simple in‑memory mock for DatabaseClient
class MockDatabaseClient {
  private store: Record<string, Vector> = {};

  async insert(_table: string, data: Vector): Promise<Vector> {
    this.store[data.id] = data;
    return data;
  }

  async selectOne(_table: string, query: { id: string }): Promise<Vector | null> {
    return this.store[query.id] ?? null;
  }

  async update(_table: string, query: { id: string }, updates: Partial<Vector>): Promise<void> {
    const existing = this.store[query.id];
    if (existing) {
      this.store[query.id] = { ...existing, ...updates } as Vector;
    }
  }

  async delete(_table: string, query: { id: string }): Promise<number> {
    if (this.store[query.id]) {
      delete this.store[query.id];
      return 1;
    }
    return 0;
  }

  async selectAll(_table: string): Promise<Vector[]> {
    return Object.values(this.store);
  }
}

// Override the singleton getter for testing
(DatabaseClient as any).getInstance = () => new MockDatabaseClient();

describe('VectorRepository', () => {
  const repo = new VectorRepository();
  const sample: Vector = { id: 'v1', x: 1, y: 2, z: 3 };

  test('create stores a vector', async () => {
    const created = await repo.create(sample);
    expect(created).toEqual(sample);
  });

  test('findById retrieves stored vector', async () => {
    const found = await repo.findById('v1');
    expect(found).toEqual(sample);
  });

  test('update modifies existing vector', async () => {
    const updates = { x: 10 };
    const updated = await repo.update('v1', updates);
    expect(updated?.x).toBe(10);
    expect(updated?.y).toBe(2);
  });

  test('list returns all vectors', async () => {
    const list = await repo.list();
    expect(list).toContainEqual(expect.objectContaining({ id: 'v1' }));
  });

  test('delete removes vector', async () => {
    const success = await repo.delete('v1');
    expect(success).toBe(true);
    const after = await repo.findById('v1');
    expect(after).toBeNull();
  });
});
