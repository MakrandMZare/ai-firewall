import axios from 'axios';

export async function queryPrompt(prompt) {
  const res = await axios.post('/v1/query', { prompt });
  return res.data;
}
