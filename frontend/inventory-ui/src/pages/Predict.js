import React, { useState } from "react";
import "../App.css";

function Predict() {
  const [productId, setProductId] = useState("");
  const [currentStock, setCurrentStock] = useState("");
  const [season, setSeason] = useState("Summer");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handlePredict = async () => {
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          product_id: productId,
          current_stock: Number(currentStock),
          season: season
        }),
      });

      if (!response.ok) throw new Error("Prediction failed");

      const data = await response.json();
      setResult(data);
    } catch {
      setError("❌ Unable to get prediction. Check backend.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-bg">
      <div className="overlay"></div>

      <div className="app-container">
        <h1 className="fancy-title">
          Seasonal Inventory Prediction
        </h1>

        <p className="subtitle">
          Predict grocery demand based on season
        </p>

        <div className="card">

          {/* Product ID */}
          <div className="input-group">
            <label className="input-label">Product ID</label>
            <input
              type="text"
              className="input-box"
              placeholder="e.g. 01-050-2246"
              value={productId}
              onChange={(e) => setProductId(e.target.value)}
            />
          </div>

          {/* Current Stock */}
          <div className="input-group">
            <label className="input-label">Current Stock</label>
            <input
              type="number"
              className="input-box"
              placeholder="e.g. 50"
              value={currentStock}
              onChange={(e) => setCurrentStock(e.target.value)}
            />
          </div>

          {/* Season Selector */}
          <div className="input-group">
            <label className="input-label">Select Season</label>
            <select
              className="input-box"
              value={season}
              onChange={(e) => setSeason(e.target.value)}
            >
              <option value="Summer">Summer</option>
              <option value="Monsoon">Monsoon</option>
              <option value="Festive">Festive</option>
              <option value="Winter">Winter</option>
            </select>
          </div>

          <button
            className="predict-btn"
            onClick={handlePredict}
            disabled={loading}
          >
            {loading ? "Predicting..." : "Predict for Season"}
          </button>
        </div>

        {/* Error */}
        {error && <p className="error">{error}</p>}

        {/* Result */}
        {result && (
          <div className="result">
            <h2 className="result-title">Seasonal Prediction Result</h2>

            <p>
              <strong>Product ID:</strong>{" "}
              <span className="result-value">{result.product_id}</span>
            </p>

            <p>
              <strong>Season:</strong>{" "}
              <span className="result-value">{season}</span>
            </p>

            <p>
              <strong>Predicted Demand:</strong>{" "}
              <span className="result-value">{result.predicted_demand}</span>
            </p>

            <p>
              <strong>Risk Status:</strong>{" "}
              <span className={`risk ${result.risk_status.toLowerCase()}`}>
                {result.risk_status}
              </span>
            </p>
          </div>
        )}
      </div>
    </div>
  );
}

export default Predict;
