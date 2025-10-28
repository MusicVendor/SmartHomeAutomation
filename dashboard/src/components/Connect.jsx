import React from "react";
import { useNavigate } from "react-router";
import './Connect.css';

export default function Connect() {
    let navigate = useNavigate();

    const [url, setUrl] = React.useState({
        writeUrl: "",
        readUrl: ""
    });

    const handleConnect = async (e) => {
        e.preventDefault();

        try {
            // If user pasted just channel ID or base URL, ensure proper formatting
            let readUrl = url.readUrl.trim();

            // Optional: validate the URL pattern
            if (!readUrl.includes("thingspeak.com")) {
            throw new Error("Please enter a valid ThingSpeak Read URL");
            }

            const res = await fetch(readUrl);

            if (!res.ok) {
            throw new Error(`Failed to fetch data (Status: ${res.status})`);
            }

            const data = await res.json();

            // Check if response has expected fields
            if (!data.channel || !data.feeds) {
            throw new Error("Invalid ThingSpeak response format");
            }
            
            localStorage.setItem("readUrl", url.readUrl);
            localStorage.setItem("writeUrl", url.writeUrl);

            console.log("ThingSpeak Data:", data);
            navigate("/dashboard");
        } catch (err) {
            console.error("Fetch Error:", err);
            alert(err.message);
        }
    };


    return(
        <div className="connect-container">
            <div className="head">
                <h1>Welcome to Dashboard</h1>
                <p>Enter your Thingspeak IDs in the fields below to connect with the cloud platform</p>
            </div>
            <form className="form">
                <label>Thingspeak Write URL:
                    <input type="text" name="writeUrl" className="url"  required onChange={(e) => setUrl({...url, writeUrl: e.target.value})} />
                </label>
                <br />
                <label>Thingspeak Read URL:
                    <input type="text" name="readUrl" className="url" required onChange={(e) => setUrl({...url, readUrl: e.target.value})} />
                </label>
                <br />
                <button type="submit" className="button" onClick={handleConnect}>Connect</button>
            </form>
        </div>
    )
}