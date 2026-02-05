export interface Explanation {
  session: string;
  regime_reason: string;
  structure_score: number;
  macro_score: number;
  macro_events: {
    event: string;
    impact: string;
    time: string;
  }[];
  confidence_note: string;
}

export interface Decision {
  symbol: string;
  bias: string;
  confidence: number;
  regime: string;
  explanation?: Explanation;
}
