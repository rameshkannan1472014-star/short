/*
 * Vector AI Core Module
 *
 * Provides a simple 2D vector implementation used throughout the project.
 * This file replaces the previous placeholder and meets the strict TypeScript
 * configuration enforced by the build gate.
 */

export class Vector {
  /** X component of the vector */
  public readonly x: number;
  /** Y component of the vector */
  public readonly y: number;

  /**
   * Create a new vector.
   * @param x - X coordinate (default 0)
   * @param y - Y coordinate (default 0)
   */
  constructor(x: number = 0, y: number = 0) {
    this.x = x;
    this.y = y;
  }

  /** Return the magnitude (length) of the vector */
  public magnitude(): number {
    return Math.hypot(this.x, this.y);
  }

  /** Return a new vector that is the sum of this and another vector */
  public add(other: Vector): Vector {
    return new Vector(this.x + other.x, this.y + other.y);
  }

  /** Return a new vector that is the difference of this and another vector */
  public subtract(other: Vector): Vector {
    return new Vector(this.x - other.x, this.y - other.y);
  }

  /** Return a new vector scaled by a scalar factor */
  public scale(factor: number): Vector {
    return new Vector(this.x * factor, this.y * factor);
  }

  /** Check equality with another vector */
  public equals(other: Vector): boolean {
    return this.x === other.x && this.y === other.y;
  }
}
