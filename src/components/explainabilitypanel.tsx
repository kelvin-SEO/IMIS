import React from "react";
import { Explanation } from "../types";

interface Props {
  explanation?: Explanation;
}

const ExplainabilityPanel: React.FC<Props> = ({ explanation }) => {
  if (!explanation) return null;

  return (
    <div className="mt-3 p-3 bg-gray-50 rounded-lg border text-sm">
      <p><strong>Session:</strong> {explanation.session}</p>
      <p><strong>Regime:</strong> {explanation.regime_reason}</p>

      <p className="mt-1">
        <strong>Structure Score:</strong> {explanation.structure_score}
      </p>
      <p>
        <strong>Macro Score:</strong> {explanation.macro_score}
      </p>

      {explanation.macro_events.length > 0 && (
        <div className="mt-2">
          <strong>Macro Events:</strong>
          <ul className="list-disc list-inside">
            {explanation.macro_events.map((e, i) => (
              <li key={i}>
                {e.event} ({e.impact})
              </li>
            ))}
          </ul>
        </div>
      )}

      <p className="mt-2 italic text-gray-600">
        {explanation.confidence_note}
      </p>
    </div>
  );
};

export default ExplainabilityPanel;
