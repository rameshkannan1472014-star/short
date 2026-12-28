import { Vector } from '../models/vector';
import { Repository } from '../interfaces/repository';

/**
 * In‑memory implementation of the Vector repository.
 * This satisfies the required CRUD contract used throughout the application.
 */
export class VectorRepository implements Repository<Vector> {
  /** Internal storage map keyed by vector ID */
  private store: Map<string, Vector> = new Map();

  /**
   * Create a new vector entry.
   * Throws an error if an entry with the same id already exists.
   */
  async create(item: Vector): Promise<Vector> {
    if (this.store.has(item.id)) {
      throw new Error(`Vector with id ${item.id} already exists`);
    }
    this.store.set(item.id, item);
    return item;
  }

  /** Retrieve a vector by its id. Returns undefined if not found. */
  async read(id: string): Promise<Vector | undefined> {
    return this.store.get(id);
  }

  /** Update an existing vector. Throws if the vector does not exist. */
  async update(id: string, updates: Partial<Vector>): Promise<Vector> {
    const existing = this.store.get(id);
    if (!existing) {
      throw new Error(`Vector with id ${id} not found`);
    }
    const updated = { ...existing, ...updates };
    this.store.set(id, updated);
    return updated;
  }

  /** Delete a vector by id. Returns true if the entry was removed. */
  async delete(id: string): Promise<boolean> {
    return this.store.delete(id);
  }

  /** List all stored vectors. */
  async list(): Promise<Vector[]> {
    return Array.from(this.store.values());
  }
}
