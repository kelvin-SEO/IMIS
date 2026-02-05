import { motion } from "framer-motion";

interface Props {
  confidence: number;
  expired: boolean;
}

const ConfidenceMeter: React.FC<Props> = ({ confidence, expired }) => {
  return (
    <div className="mt-2">
      <div className="h-2 bg-gray-200 rounded">
        <motion.div
          className={`h-2 rounded ${expired ? "bg-gray-400" : "bg-indigo-500"}`}
          animate={{ width: `${confidence * 100}%` }}
          transition={{ duration: 0.6 }}
        />
      </div>
      <p className="text-xs mt-1 text-gray-600">
        Confidence: {(confidence * 100).toFixed(1)}%
        {expired && " (Decayed)"}
      </p>
    </div>
  );
};

export default ConfidenceMeter;
