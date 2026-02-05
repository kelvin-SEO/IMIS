import React from "react";
import { Metrics } from "../types";

interface Props {
  metrics: Metrics;
}   

const MetricsPanel = ({ metrics }) => (
  <div className="p-4 bg-white rounded-xl shadow">
    <h3 className="font-semibold mb-2">System Validation</h3>

    <p>Avg Brier Score: <strong>{metrics.avgBrier}</strong></p>
    <p>Calibration Error: <strong>{metrics.calibration}</strong></p>

    <p className="text-xs text-gray-500 mt-2">
      Lower scores indicate better probabilistic calibration.
    </p>
  </div>
);
export default MetricsPanel;