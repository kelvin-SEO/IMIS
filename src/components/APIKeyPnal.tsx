import React from "react";
import { useUser } from "../hooks/useUser";
import LoadingSpinner from "./LoadingSpinner";

const APIKeyPanel = ({ apiKey }: { apiKey: string }) => (
  <div className="p-4 rounded-lg shadow bg-white mt-4">
    <h3 className="font-semibold mb-2">Your API Key</h3>
    <input
      type="text"
      readOnly
      value={apiKey}
      className="w-full border rounded p-2 text-sm"
    />
    <p className="text-xs text-gray-500 mt-1">
      Use this key in the <code>X-API-KEY</code> header to access your tiered endpoints.
    </p>
  </div>
);
