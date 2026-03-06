import React, { useState } from 'react';
import { predictSpam } from '../api/api';

function Form() {
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const response = await predictSpam(text);
      setResult(response.data.prediction);
    } catch (error) {
      console.error(error);
      setResult('Error: Unable to get prediction');
    }
  };

  return (
    <div className="p-4 max-w-md mx-auto">
      <h1 className="text-2xl font-bold mb-4">Bilingual Spam Text Detector</h1>
      <form onSubmit={handleSubmit}>
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          className="textarea textarea-bordered w-full mb-4"
          placeholder="Enter a text message..."
        />
        <button className="btn btn-primary w-full" type="submit" disabled={!text.trim()}>
          Detect
        </button>
      </form>
      {result && (
        <div className="mt-4 p-4 border rounded">
          <h2 className="text-lg font-semibold">Prediction:</h2>
          <p className="text-md">{result}</p>
        </div>
      )}
    </div>
  );
}

export default Form;
