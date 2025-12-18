const fs = require('fs');
const path = require('path');

const parseYaml = (filePath) => {
  const fileContent = fs.readFileSync(filePath, 'utf8');
  const yamlContent = fileContent.replace(/---\n/g, '');
  return require('js-yaml').safeLoad(yamlContent);
};

const parseJson = (filePath) => {
  return JSON.parse(fs.readFileSync(filePath, 'utf8'));
};

const parseFile = (filePath, fileFormat) => {
  if (fileFormat === 'yaml') {
    return parseYaml(filePath);
  } else if (fileFormat === 'json') {
    return parseJson(filePath);
  } else {
    throw new Error(`Unsupported file format: ${fileFormat}`);
  }
};

module.exports = { parseFile };