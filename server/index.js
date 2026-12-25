import app from './app.js';

const PORT = process.env.PORT || 3001;
const server = app.listen(PORT, () => {
  console.log(`Restaurant backend listening on http://localhost:${PORT}`);
});
export default server;
