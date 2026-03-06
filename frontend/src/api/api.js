import axios from 'axios';

const API = axios.create({
  baseURL: 'http://127.0.0.1:5000', // This is the Flask server URL
});

export const predictSpam = (text) => {
  return API.post('/predict', { text });  // Sending POST request to /predict
};

