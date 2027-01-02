import { getGreeting } from '../src/index';

test('getGreeting returns correct message', () => {
  const result = getGreeting('Vector');
  expect(result).toBe('Hello, Vector!');
});
