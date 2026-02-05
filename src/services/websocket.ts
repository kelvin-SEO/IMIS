import { Decision } from "../types";

type Callback = (decision: Decision) => void;

export class DecisionWebSocket {
    private ws: WebSocket;
    private callback: Callback;

    constructor(url: string, callback: Callback) {
        this.callback = callback;
        this.ws = new WebSocket(url);

        this.ws.onopen = () => console.log("WebSocket connected");
        this.ws.onmessage = (event) => {
            const data: Decision = JSON.parse(event.data);
            this.callback(data);
        };
        this.ws.onclose = () => console.log("WebSocket disconnected");
    }

    close() {
        this.ws.close();
    }
}
