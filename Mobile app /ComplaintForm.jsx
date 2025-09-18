import React, { useState } from "react";

function ComplaintForm() {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [latitude, setLatitude] = useState(null);
  const [longitude, setLongitude] = useState(null);
  const [image, setImage] = useState(null);
  const [message, setMessage] = useState("");

  // 📍 Get GPS Location
  const getLocation = () => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        (pos) => {
          setLatitude(pos.coords.latitude);
          setLongitude(pos.coords.longitude);
        },
        (err) => {
          console.error(err);
          setMessage("Failed to get location.");
        }
      );
    } else {
      setMessage("Geolocation is not supported.");
    }
  };

  // 📤 Submit Complaint
  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!latitude || !longitude) {
      setMessage("Please get your location first.");
      return;
    }

    const formData = new FormData();
    formData.append("title", title);
    formData.append("description", description);
    formData.append("latitude", latitude);
    formData.append("longitude", longitude);
    if (image) {
      formData.append("image", image);
    }

    try {
      const res = await fetch("http://127.0.0.1:8000/complaints/", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) throw new Error("Request failed");
      const data = await res.json();
      setMessage("✅ Complaint submitted! ID: " + data.issue);
    } catch (err) {
      console.error(err);
      setMessage("❌ Failed to submit complaint.");
    }
  };

  return (
    <div style={{ maxWidth: "500px", margin: "auto" }}>
      <h2>Submit a Complaint</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
        />
        <br />
        <textarea
          placeholder="Description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          required
        />
        <br />
        <button type="button" onClick={getLocation}>
          📍 Get Location
        </button>
        {latitude && longitude && (
          <p>
            Location: {latitude}, {longitude}
          </p>
        )}
        <br />
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setImage(e.target.files[0])}
        />
        <br />
        <button type="submit">Submit Complaint</button>
      </form>
      <p>{message}</p>
    </div>
  );
}

export default ComplaintForm;
