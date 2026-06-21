const WS_URL = "ws://127.0.0.1:8000/ws/prices";
let ws;

function connectWebSocket() {
    ws = new WebSocket(WS_URL);
    ws.onopen = function() {
        console.log("WebSocket connected!");
    };
    ws.onmessage = function(event) {
        var message = JSON.parse(event.data);
        if (message.type === "price_update") {
            updatePrices(message.data);
        }
    };
    ws.onclose = function() {
        setTimeout(connectWebSocket, 3000);
    };
}

function updatePrices(data) {
    var grid = document.getElementById("price-grid");
    for (var symbol in data) {
        var price = data[symbol];
        var id = "card-" + symbol;
        var card = document.getElementById(id);
        if (!card) {
            card = document.createElement("div");
            card.id = id;
            card.className = "price-card";
            grid.appendChild(card);
        }
        var change = price.change_pct >= 0 ? "positive" : "negative";
        card.innerHTML = "<div class='symbol'>" + symbol + "</div><div class='price'>$" + price.price.toFixed(2) + "</div><div class='change " + change + "'>" + (price.change_pct >= 0 ? "+" : "") + price.change_pct.toFixed(2) + "%</div>";
    }
}

window.addEventListener("load", function() {
    getToken();
    connectWebSocket();
});