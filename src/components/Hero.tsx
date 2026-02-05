import React from "react";

const Hero: React.FC = () => {
  return (
    <section className="bg-gradient-to-r from-indigo-600 to-purple-600 text-white py-24 px-6 text-center">
      <h1 className="text-4xl md:text-5xl font-bold mb-4">
        Real-Time Market Intelligence for Forex & Stocks
      </h1>
      <p className="text-lg md:text-xl mb-8">
        Live decisions, bias, and regime analysis — powered by calibrated AI and macro events.
      </p>
      <a
        href="#pricing"
        className="bg-white text-indigo-600 font-semibold px-6 py-3 rounded-lg hover:bg-gray-200 transition"
      >
        Join Beta
      </a>
    </section>
  );
};

export default Hero;
