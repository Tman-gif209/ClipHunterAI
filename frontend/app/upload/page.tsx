"use client";

import { useState } from "react";
import { supabase } from "../../lib/supabase";

export default function UploadPage() {
  const [file, setFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);

async function uploadVideo() {
  if (!file) {
    alert("Select a video first");
    return;
  }

  setUploading(true);

  const filePath = `uploads/${Date.now()}-${file.name}`;

  const { error } = await supabase.storage
    .from("videos")
    .upload(filePath, file);

  if (error) {
    setUploading(false);
    alert(error.message);
    return;
  }

  const { error: dbError } = await supabase
    .from("uploads")
    .insert([
      {
        filename: file.name,
        status: "uploaded",
      },
    ]);

  setUploading(false);

  if (dbError) {
    alert(dbError.message);
    return;
  }

  alert("Video uploaded and saved!");
}

  return (
    <div className="min-h-screen bg-black text-white flex items-center justify-center">
      <div className="bg-zinc-900 p-10 rounded-xl w-[600px]">

        <h1 className="text-4xl font-bold">
          Upload Video
        </h1>

        <input
          type="file"
          accept="video/*"
          className="mt-8"
          onChange={(e) => {
            if (e.target.files?.[0]) {
              setFile(e.target.files[0]);
            }
          }}
        />

        {file && (
          <p className="mt-4 text-green-400">
            Selected: {file.name}
          </p>
        )}

        <button
          onClick={uploadVideo}
          disabled={uploading}
          className="mt-8 bg-blue-600 hover:bg-blue-700 px-6 py-3 rounded-lg"
        >
          {uploading ? "Uploading..." : "Upload Video"}
        </button>
      </div>
    </div>
  );
}