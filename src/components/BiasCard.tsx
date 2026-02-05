import React from "react";
import { Decision } from "../types";
import { regimeStyles } from "../utils/regime";
import ExplainabilityPanel from "./ExplainabilityPanel";
import { useState } from "react";
import ConfidenceMeter from "./ConfidenceMeter";

const BiasCard: React.FC<Props> = ({ decision }) => {
  const [open, setOpen] = useState(false);

  return (
    <div className="p-4 rounded-xl shadow bg-white">
      {/* header content */}

      <button
        onClick={() => setOpen(!open)}
        className="text-xs text-indigo-600 mt-2"
      >
        {open ? "Hide analysis" : "Why this view?"}
      </button>

      {open && <ExplainabilityPanel explanation={decision.explanation} />}
    </div>
  );
};

<ConfidenceMeter
  confidence={decision.confidence}
  expired={decision.expired}
/>  

interface Props {
  decision: Decision;
}

const BiasCard: React.FC<Props> = ({ decision }) => {
  const { symbol, bias, confidence, regime } = decision;

  const biasColor =
    bias === "Bullish" ? "border-green-500" :
    bias === "Bearish" ? "border-red-500" :
    "border-gray-400";

  const opacity = confidence < 60 ? "opacity-60" : "opacity-100";

  const regimeStyle = regimeStyles[regime] || regimeStyles["Inactive"];

  return (
    <div
      className={`p-4 rounded-xl shadow border-l-4 ${biasColor} ${opacity} bg-white`}
    >
      {/* Header */}
      <div className="flex justify-between items-center mb-2">
        <h2 className="text-lg font-bold">{symbol}</h2>

        {/* Regime Badge */}
        <span
          className={`text-xs px-2 py-1 rounded border ${regimeStyle.color}`}
          title={regimeStyle.description}
        >
          {regimeStyle.icon} {regime}
        </span>
      </div>

      {/* Body */}
      <p>Bias: <strong>{bias}</strong></p>
      <p>Confidence: <strong>{confidence}%</strong></p>
    </div>
  );
};

export default BiasCard;
