export const DecisionSchema = {
  decision: 'string',
  promptModified: 'string',
  risks: [{ type: 'string', match: 'string' }],
  explanation: 'string'
};
