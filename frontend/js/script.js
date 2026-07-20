
const map = L.map('map').setView([-12.0651, -77.0186], 15);

L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '© OpenStreetMap contributors'
}).addTo(map);

let startMarker = null;
let endMarker = null;
let routeLine = null;

let startCoords = null;
let endCoords = null;

map.on('click', function(e) {
    const lat = e.latlng.lat.toFixed(6);
    const lng = e.latlng.lng.toFixed(6);

    if (!startCoords) {
        startCoords = { lat, lng };
        startMarker = L.marker([lat, lng], { draggable: false }).addTo(map)
            .bindPopup("<b>Inicio</b>").openPopup();
        document.getElementById('start-coord').innerText = `${lat}, ${lng}`;
    } else if (!endCoords) {
        
        endCoords = { lat, lng };
        endMarker = L.marker([lat, lng], { draggable: false }).addTo(map)
            .bindPopup("<b>Fin 🏁</b>").openPopup();
        document.getElementById('end-coord').innerText = `${lat}, ${lng}`;
        
        
        document.getElementById('btn-route').disabled = false;
    }
});


document.getElementById('btn-route').addEventListener('click', async () => {
    const algorithm = document.getElementById('algorithm').value;
    const btn = document.getElementById('btn-route');
    btn.innerText = "Calculando... ⌛";
    btn.disabled = true;

    const payload = {
        start_lat: parseFloat(startCoords.lat),
        start_lon: parseFloat(startCoords.lng),
        end_lat: parseFloat(endCoords.lat),
        end_lon: parseFloat(endCoords.lng),
        algorithm: algorithm
    };

    try {
        const response = await fetch('http://127.0.0.1:8000/calculate-route', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (response.ok && data.status === "success") {
            const pathCoords = data.coordinates;
            
            if (routeLine) { map.removeLayer(routeLine); }
            routeLine = L.polyline(pathCoords, { color: '#3498db', weight: 6, opacity: 0.8 }).addTo(map);
            map.fitBounds(routeLine.getBounds());
            
            const km = (data.distance_meters / 1000).toFixed(2);
            document.getElementById('distance-val').innerText = km;
            document.getElementById('result-box').style.display = 'block';

        } else {
            alert(`Error: ${data.detail || "Could not calculate the route."}`);
        }
    } catch (error) {
        console.error(error);
        alert("Could not connect to the Backend. Make sure FastAPI is running.");
    } finally {
        btn.innerText = "Calculate Route";
        btn.disabled = false;
    }
});

document.getElementById('btn-clear').addEventListener('click', () => {
    if (startMarker) map.removeLayer(startMarker);
    if (endMarker) map.removeLayer(endMarker);
    if (routeLine) map.removeLayer(routeLine);
    
    startMarker = null;
    endMarker = null;
    routeLine = null;
    startCoords = null;
    endCoords = null;

    document.getElementById('start-coord').innerText = "No seleccionado";
    document.getElementById('end-coord').innerText = "No seleccionado";
    document.getElementById('result-box').style.display = 'none';
    document.getElementById('btn-route').disabled = true;
});