// HTML validation test for index.html
// Requires the `html-validate` package (npm install --save-dev html-validate)

const { HtmlValidate } = require('html-validate');
const fs = require('fs');
const path = require('path');

describe('index.html validation', () => {
  const validator = new HtmlValidate({
    // Basic configuration – can be extended as needed
    rules: {
      "doctype-first": "error",
      "html-charset": "error",
      "title-require": "error",
      "heading-order": "error",
    },
  });

  it('should have valid HTML without parsing errors', () => {
    const filePath = path.join(__dirname, '..', 'index.html');
    const html = fs.readFileSync(filePath, 'utf8');
    const report = validator.validateString(html);
    // Expect no errors
    expect(report.errorCount).toBe(0);
  });
});
