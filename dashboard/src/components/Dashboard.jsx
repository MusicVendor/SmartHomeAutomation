import React, { useEffect, useState } from "react";
import "./Connect.css"; // Reuse same CSS for consistent theme
import { useNavigate } from "react-router";

export default function Dashboard() {
  const navigate = useNavigate();

  const [data, setData] = useState({
    latitude: "--",
    longitude: "--",
    fan_speed: "--",
    red: "--",
    green: "--",
    blue: "--",
    save_point: "--",
  });

  // Your ThingSpeak Read API URL
  const READ_URL = localStorage.getItem("readUrl");
  const WRITE_URL = localStorage.getItem("writeUrl");

  const fetchThingSpeakData = async () => {
    try {
      const res = await fetch(READ_URL);
      if (!res.ok) throw new Error("Failed to fetch ThingSpeak data");

      const json = await res.json();
      const latest = json.feeds[0]; // latest entry

      setData({
        latitude: latest.field1 || "--",
        longitude: latest.field2 || "--",
        fan_speed: latest.field3 || "--",
        red: latest.field4 || "--",
        green: latest.field5 || "--",
        blue: latest.field6 || "--",
      });
    } 
    catch (err) {
      console.error("Error fetching data:", err);
    }
  };

  useEffect(() => {
    fetchThingSpeakData();
    const interval = setInterval(fetchThingSpeakData, 5000); // refresh every 5s
    return () => clearInterval(interval);
  }, []);

  const showModal = () => {
    const newLat = prompt("Enter new Latitude:", data.latitude);
    const newLon = prompt("Enter new Longitude:", data.longitude);
    const newFan = prompt("Enter new Fan Speed:", data.fan_speed);
    const newRed = prompt("Enter new Red:", data.red);
    const newBlue = prompt("Enter new Blue:", data.blue);
    const newGreen = prompt("Enter new Green:", data.green);
    if (newLat !== null && newLon !== null) {
      const writeUrl = `${WRITE_URL}&field1=${newLat}&field2=${newLon}&field3=${newFan}&field4=${newRed}&field5=${newGreen}&field6=${newBlue}&field7=${1}`;
        fetch(writeUrl)
            .then((res) => {
                if (!res.ok) throw new Error("Failed to update ThingSpeak data");
                alert("Location updated successfully!");
                setTimeout(fetchThingSpeakData, 16000); // Refresh data after update
            })
            .catch((err) => {
                console.error("Error updating data:", err);
                alert("Failed to update location.");
            });
    }
  };

  const handleOverride = () => {
    const writeUrl = `${WRITE_URL}&field7=${0}`;    
    fetch(writeUrl)
        .then((res) => {
            if (!res.ok) throw new Error("Failed to update ThingSpeak data");
            alert("Manual Override turned off!");
            setTimeout(fetchThingSpeakData, 16000); // Refresh data after update
        })
        .catch((err) => {
            console.error("Error updating data:", err);
            alert("Failed to update Manual Override.");
        });
    };

  return (
    <div className="connect-container">
      <div className="head">
        <h1>Smart Home Dashboard</h1>
        <p>Real-time Data from ThingSpeak Cloud</p>
      </div>

      <div className="dashboard">
        <div className="card">
          <h3>📍 Location</h3>
          <p><b>Latitude:</b> {data.latitude}</p>
          <p><b>Longitude:</b> {data.longitude}</p>
        </div>

        <div className="card">
          <h3>🌀 Fan Speed</h3>
          <p>{data.fan_speed}</p>
        </div>

        <div className="card">
          <h3>🎨 LED Colors</h3>
          <div
            className="color-preview"
            style={{
              backgroundColor: `rgb(${data.red || 0}, ${data.green || 0}, ${data.blue || 0})`,
            }}
          ></div>
          <p>
            R: {data.red} | G: {data.green} | B: {data.blue}
          </p>
        </div>
      </div>

      <div className="button-group">
        <button className="button" onClick={() => navigate("/")}>
            Disconnect
        </button>
        <button className="button" onClick={showModal}>
            Edit
        </button>
        <button className="button" onClick={handleOverride}>
            Manual Override Off
        </button>
      </div>
    </div>
  );
}
