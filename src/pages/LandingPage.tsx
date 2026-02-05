import React from "react";
import Hero from "../components/Hero";
import Features from "../components/Features";
import ScreenshotCarousel from "../components/ScreenshotCarousel";
import Pricing from "../components/Pricing";
import Footer from "../components/Footer";

const LandingPage: React.FC = () => {
  return (
    <div>
      <Hero />
      <Features />
      <ScreenshotCarousel />
      <Pricing />
      <Footer />
    </div>
  );
};

export default LandingPage;
