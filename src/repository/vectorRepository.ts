// src/repository/vectorRepository.ts

/**
 * VectorRepository provides basic CRUD operations for Vector entities.
 * This implementation follows the existing project conventions:
 *   - All repository classes are exported as default.
 *   - Methods return Promises to allow async usage.
 */

import { Vector } from '../models/vector';
import { DatabaseClient } from '../utils/databaseClient';

export default class VectorRepository {
  private db: DatabaseClient;

  constructor(dbClient?: DatabaseClient) {
    // Allow injection of a mock client for testing; otherwise use singleton.
    this.db = dbClient ?? DatabaseClient.getInstance();
  }

  async create(vector: Vector): Promise<Vector> {
    const result = await this.db.insert('vectors', vector);
    return result as Vector;
  }

  async findById(id: string): Promise<Vector | null> {
    const result = await this.db.selectOne('vectors', { id });
    return result ? (result as Vector) : null;
  }

  async update(id: string, updates: Partial<Vector>): Promise<Vector | null> {
    const existing = await this.findById(id);
    if (!existing) return null;
    const updated = { ...existing, ...updates };
    await this.db.update('vectors', { id }, updates);
    return updated as Vector;
  }

  async delete(id: string): Promise<boolean> {
    const affected = await this.db.delete('vectors', { id });
    return affected > 0;
  }

  async list(): Promise<Vector[]> {
    const rows = await this.db.selectAll('vectors');
    return rows as Vector[];
  }
}
