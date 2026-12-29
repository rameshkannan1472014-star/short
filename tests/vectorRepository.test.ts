import { VectorRepository } from '../src/repository/vectorRepository';
import { DatabaseClient } from '../src/utils/databaseClient';
import { Vector } from '../src/models/vector';
import { Pool } from 'pg';
import { mocked } from 'ts-jest/utils';

jest.mock('pg');

const mockQuery = jest.fn();
(mocked(Pool).mockImplementation(() => ({ query: mockQuery } as any)) as any);

describe('VectorRepository', () => {
  let repo: VectorRepository;
  const dbClient = new DatabaseClient('postgres://test');

  beforeEach(() => {
    repo = new VectorRepository(dbClient);
    mockQuery.mockReset();
  });

  it('creates a vector', async () => {
    const vec: Vector = { id: '1', data: { x: 10 } };
    mockQuery.mockResolvedValue({ rows: [vec], rowCount: 1 });
    const result = await repo.create(vec);
    expect(result).toEqual(vec);
    expect(mockQuery).toHaveBeenCalledWith(
      expect.stringContaining('INSERT INTO vectors'),
      [vec.id, JSON.stringify(vec.data)]
    );
  });

  it('gets a vector by id', async () => {
    const vec: Vector = { id: '2', data: { y: 20 } };
    mockQuery.mockResolvedValue({ rows: [vec], rowCount: 1 });
    const result = await repo.getById('2');
    expect(result).toEqual(vec);
  });

  it('returns null when vector not found', async () => {
    mockQuery.mockResolvedValue({ rows: [], rowCount: 0 });
    const result = await repo.getById('nonexistent');
    expect(result).toBeNull();
  });

  it('updates a vector', async () => {
    const vec: Vector = { id: '3', data: { z: 30 } };
    mockQuery.mockResolvedValue({ rows: [vec], rowCount: 1 });
    const result = await repo.update(vec);
    expect(result).toEqual(vec);
  });

  it('deletes a vector', async () => {
    mockQuery.mockResolvedValue({ rowCount: 1 });
    const result = await repo.delete('3');
    expect(result).toBeTruthy();
  });
});
