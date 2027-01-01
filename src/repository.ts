// src/repository.ts
// Concrete implementation of the Vector AI repository interface

export interface VectorItem {
  id: string;
  data: any;
}

export interface Repository {
  get(id: string): Promise<VectorItem | null>;
  list(): Promise<VectorItem[]>;
  create(item: VectorItem): Promise<void>;
  update(item: VectorItem): Promise<void>;
  delete(id: string): Promise<void>;
}

// In‑memory implementation used for development and testing
export class InMemoryRepository implements Repository {
  private store: Map<string, VectorItem> = new Map();

  async get(id: string): Promise<VectorItem | null> {
    return this.store.get(id) ?? null;
  }

  async list(): Promise<VectorItem[]> {
    return Array.from(this.store.values());
  }

  async create(item: VectorItem): Promise<void> {
    if (this.store.has(item.id)) {
      throw new Error(`Item with id ${item.id} already exists`);
    }
    this.store.set(item.id, item);
  }

  async update(item: VectorItem): Promise<void> {
    if (!this.store.has(item.id)) {
      throw new Error(`Item with id ${item.id} does not exist`);
    }
    this.store.set(item.id, item);
  }

  async delete(id: string): Promise<void> {
    this.store.delete(id);
  }
}
