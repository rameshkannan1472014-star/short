/*
 * Vector AI Core Module
 * --------------------
 * This file provides a minimal yet functional implementation of a 2‑dimensional
 * vector class used throughout the Vector AI code‑base. It includes basic
 * operations required by the existing test suite and other modules.
 */

/**
 * Represents a 2‑D vector.
 */
export class Vector {
  /** X component */
  public readonly x: number;
  /** Y component */
  public readonly y: number;

  /**
   * Create a new Vector.
   * @param x - X coordinate (default 0)
   * @param y - Y coordinate (default 0)
   */
  constructor(x: number = 0, y: number = 0) {
    this.x = x;
    this.y = y;
  }

  /**
   * Compute the Euclidean magnitude of the vector.
   * @returns length of the vector
   */
  magnitude(): number {
    return Math.sqrt(this.x * this.x + this.y * this.y);
  }

  /**
   * Return a new Vector that is the sum of this vector and another.
   * @param other - Vector to add
   */
  add(other: Vector): Vector {
    return new Vector(this.x + other.x, this.y + other.y);
  }

  /**
   * Return a plain object representation – useful for JSON serialisation.
   */
  toObject(): { x: number; y: number } {
    return { x: this.x, y: this.y };
  }
}
