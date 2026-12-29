import { Vector } from '../models/vector';
import { DatabaseClient } from '../utils/databaseClient';

/**
 * VectorRepository provides CRUD operations for Vector entities.
 * It uses DatabaseClient which is a thin wrapper around the underlying DB driver.
 */
export class VectorRepository {
  private db: DatabaseClient;

  constructor(dbClient: DatabaseClient) {
    this.db = dbClient;
  }

  /** Create a new Vector record */
  async create(vector: Vector): Promise<Vector> {
    const result = await this.db.query('INSERT INTO vectors (id, data) VALUES ($1, $2) RETURNING *', [
      vector.id,
      JSON.stringify(vector.data),
    ]);
    return this.mapRowToVector(result.rows[0]);
  }

  /** Retrieve a Vector by its ID */
  async getById(id: string): Promise<Vector | null> {
    const result = await this.db.query('SELECT * FROM vectors WHERE id = $1', [id]);
    if (result.rowCount === 0) {
      return null;
    }
    return this.mapRowToVector(result.rows[0]);
  }

  /** Update an existing Vector */
  async update(vector: Vector): Promise<Vector> {
    const result = await this.db.query(
      'UPDATE vectors SET data = $2 WHERE id = $1 RETURNING *',
      [vector.id, JSON.stringify(vector.data)]
    );
    return this.mapRowToVector(result.rows[0]);
  }

  /** Delete a Vector by ID */
  async delete(id: string): Promise<boolean> {
    const result = await this.db.query('DELETE FROM vectors WHERE id = $1', [id]);
    return result.rowCount > 0;
  }

  /** Helper to map a DB row to a Vector instance */
  private mapRowToVector(row: any): Vector {
    return {
      id: row.id,
      data: JSON.parse(row.data),
    };
  }
}
