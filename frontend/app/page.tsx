"use client";

import Link from "next/link";

import { useState } from "react";

export default function Home() {
  const [videoUrl, setVideoUrl] = useState("");
  const [progress, setProgress] = useState(0);
  const [status, setStatus] = useState("Ready");
  const [loading, setLoading] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);

  const [clips, setClips] = useState<any[]>([]);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  
const stages = [
  "Transcribing video...",
  "Finding viral moments...",
  "Generating captions...",
  "Generating titles...",
  "Exporting clips...",
  "Done!",
];

const generateClips = async () => {
  try {
    setLoading(true);

    const formData = new FormData();

    if (selectedFile) {
      formData.append(
        "file",
        selectedFile
      );
    }

    if (videoUrl.trim()) {
      formData.append(
        "video_url",
        videoUrl
      );
    }

    formData.append(
      "clip_length",
      "30"
    );

    const progressInterval = setInterval(async () => {
  try {
    const response = await fetch(
      "https://cliphunterai-backend.onrender.com/progress"
    );

    const data = await response.json();

    setProgress(data.percent);
    setStatus(data.status);

    if (data.percent >= 100) {
      clearInterval(progressInterval);
    }
  } catch (err) {
    console.error(err);
  }
}, 1000);

    const response = await fetch(
      "https://cliphunterai-backend.onrender.com/generate-clips",
      {
        method: "POST",
        body: formData,
      }
    );

    const data = await response.json();
    clearInterval(progressInterval);

    console.log(data);

    if (data.success) {
      setClips(data.clips);

      document
        .getElementById("results")
        ?.scrollIntoView({
          behavior: "smooth",
        });

      setStatus(
        `Generated ${data.total_clips} clips`
      );
    } else {
      alert(
        data.message ||
        "Failed to generate clips"
      );
    }

  } catch (error) {
    console.error(error);
  } finally {
    setLoading(false);
  }
};

  const copyTags = (tags: string[]) => {
    navigator.clipboard.writeText(tags.join(" "));
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-black via-gray-950 to-gray-900 text-white">

      {/* Navbar */}

      <header className="sticky top-0 z-50 bg-black/50 backdrop-blur-md border-b border-gray-800">
  <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">

    <h1 className="text-3xl font-bold text-green-500">
      ClipHunter AI
    </h1>

    <nav className="flex items-center gap-6">

      <a
        href="#features"
        className="text-gray-300 hover:text-green-500 transition"
      >
        Features
      </a>

      <a
        href="#generator"
        className="text-gray-300 hover:text-green-500 transition"
      >
        Generator
      </a>

      <a
        href="#results"
        className="text-gray-300 hover:text-green-500 transition"
      >
        Results
      </a>

      <Link
        href="/pricing"
        className="text-gray-300 hover:text-green-500 transition"
      >
        Pricing
      </Link>

      <div className="relative">

        <button
          onClick={() => setMenuOpen(!menuOpen)}
          className="w-11 h-11 rounded-full bg-green-600 flex items-center justify-center font-bold text-lg hover:bg-green-700"
        >
          U
        </button>

        {menuOpen && (

          <div className="absolute right-0 mt-3 w-56 bg-gray-900 border border-gray-700 rounded-2xl overflow-hidden shadow-xl">

            <div className="px-4 py-3 border-b border-gray-700">

              <p className="font-semibold">
                User
              </p>

              <p className="text-sm text-gray-400">
                user@email.com
              </p>

            </div>

            <Link
              href="/dashboard"
              className="block px-4 py-3 hover:bg-gray-800"
            >
              Dashboard
            </Link>

            <Link
              href="/history"
              className="block px-4 py-3 hover:bg-gray-800"
            >
              My Clips
            </Link>

            <Link
              href="/pricing"
              className="block px-4 py-3 hover:bg-gray-800"
            >
              Upgrade Plan
            </Link>

            <Link
              href="/settings"
              className="block px-4 py-3 hover:bg-gray-800"
            >
              Settings
            </Link>

            <Link
              href="/login"
              className="block px-4 py-3 text-red-400 hover:bg-gray-800"
            >
              Logout
            </Link>

          </div>

        )}

      </div>

    </nav>

  </div>
</header>
      {/* Hero */}

      <section className="max-w-7xl mx-auto px-6 py-24 text-center">

        <h1 className="text-6xl md:text-7xl font-extrabold mb-8">
          Turn Long Videos Into
          <span className="text-green-500">
            {" "}Viral Clips
          </span>
        </h1>

        <p className="max-w-3xl mx-auto text-xl text-gray-300 mb-10">
          Upload podcasts, interviews, webinars and YouTube videos.
          Our AI finds the best moments, creates engaging highlights,
          generates hashtags and helps you grow faster on TikTok,
          Instagram Reels and YouTube Shorts.
        </p>

        <a
          href="#generator"
          className="inline-block bg-green-600 hover:bg-green-700 px-8 py-4 rounded-xl font-bold transition"
        >
          Generate Clips
        </a>

      </section>

      <section className="pb-24">
  <div className="max-w-6xl mx-auto px-6">

    <div className="grid md:grid-cols-4 gap-6">

      <div className="bg-white/5 border border-gray-800 rounded-3xl p-6 text-center">
        <h3 className="text-4xl font-bold text-green-500">
          10K+
        </h3>
        <p className="text-gray-400">
          Clips Generated
        </p>
      </div>

      <div className="bg-white/5 border border-gray-800 rounded-3xl p-6 text-center">
        <h3 className="text-4xl font-bold text-green-500">
          92%
        </h3>
        <p className="text-gray-400">
          Viral Score Accuracy
        </p>
      </div>

      <div className="bg-white/5 border border-gray-800 rounded-3xl p-6 text-center">
        <h3 className="text-4xl font-bold text-green-500">
          AI
        </h3>
        <p className="text-gray-400">
          Powered Highlights
        </p>
      </div>

      <div className="bg-white/5 border border-gray-800 rounded-3xl p-6 text-center">
        <h3 className="text-4xl font-bold text-green-500">
          5
        </h3>
        <p className="text-gray-400">
          Title Suggestions
        </p>
      </div>

    </div>

  </div>
</section>

      {/* Features */}

      <section
  id="features"
  className="max-w-7xl mx-auto px-6 pb-24"
>
  <h2 className="text-4xl font-bold text-center mb-16">
    Features
  </h2>

  <div className="grid md:grid-cols-3 gap-6">

    <div className="bg-white/5 border border-gray-800 rounded-3xl p-6">
      <h3 className="text-xl font-bold mb-3">
        AI Detection
      </h3>
      <p className="text-gray-400">
        Automatically finds engaging moments in long videos.
      </p>
    </div>

    <div className="bg-white/5 border border-gray-800 rounded-3xl p-6">
      <h3 className="text-xl font-bold mb-3">
        Viral Scoring
      </h3>
      <p className="text-gray-400">
        Predicts how well a clip may perform on social platforms.
      </p>
    </div>

    <div className="bg-white/5 border border-gray-800 rounded-3xl p-6">
      <h3 className="text-xl font-bold mb-3">
        Auto Hashtags
      </h3>
      <p className="text-gray-400">
        Generate social media hashtags instantly.
      </p>
    </div>

    <div className="bg-white/5 border border-gray-800 rounded-3xl p-6">
      <h3 className="text-xl font-bold mb-3">
        Fast Export
      </h3>
      <p className="text-gray-400">
        Download clips ready for TikTok, Reels and Shorts.
      </p>
    </div>

    <div className="bg-white/5 border border-gray-800 rounded-3xl p-6">
      <h3 className="text-xl font-bold mb-3">
        AI Titles
      </h3>
      <p className="text-gray-400">
        Generate 5 viral title suggestions automatically.
      </p>
    </div>

    <div className="bg-white/5 border border-gray-800 rounded-3xl p-6">
      <h3 className="text-xl font-bold mb-3">
        Smart Captions
      </h3>
      <p className="text-gray-400">
        TikTok-style animated subtitles with highlighted keywords.
      </p>
    </div>

  </div>
</section>
      {/* Generator */}

      <section
        id="generator"
        className="max-w-5xl mx-auto px-6 pb-24"
      >

        <div className="bg-white/5 border border-gray-800 rounded-3xl p-8">

          <h2 className="text-4xl font-bold mb-8 text-center">
            Generate Clips
          </h2>

          <input
            type="text"
            placeholder="Paste YouTube URL here..."
            value={videoUrl}
            onChange={(e) => setVideoUrl(e.target.value)}
            className="w-full p-4 rounded-xl bg-gray-900 border border-gray-700 mb-5"
          />

          <input
            type="file"
            onChange={(e) =>
              setSelectedFile(
                e.target.files?.[0] || null
          )
        }
  className="w-full p-4 rounded-xl bg-gray-900 border border-gray-700 mb-5"
/>

          <button
            onClick={generateClips}
            className="w-full py-4 rounded-xl bg-green-600 hover:bg-green-700 font-bold transition"
          >
            Generate Viral Clips
          </button>

          {loading && (
            <div className="flex justify-center mb-6">
              <div className="animate-spin rounded-full h-12 w-12 border-b-4 border-green-500"></div>
                </div>
            )}
            <div className="mt-8">

              <div className="w-full bg-gray-800 rounded-full h-5">

                <div
                  className="bg-green-500 h-5 rounded-full transition-all duration-300"
                  style={{ width: `${progress}%` }}
                />

              </div>

              <p className="text-center mt-3 text-gray-300">
                {status} ({progress}%)
              </p>

            </div>

        </div>

      </section>

      {/* Results */}

      <section
        id="results"
        className="max-w-7xl mx-auto px-6 pb-24"
      >

        <h2 className="text-4xl font-bold text-center mb-12">
          Generated Clips ({clips.length})
        </h2>

        <div className="grid lg:grid-cols-3 md:grid-cols-2 gap-8">
          
          {clips.map((clip, index) => (
            <div
              key={index}
              className="bg-white/5 border border-gray-800 rounded-3xl p-6"
            >

              <h3 className="text-2xl font-bold mb-4">
                {clip.title}
              </h3>
              <p className="text-gray-300 mb-4">
                {clip.description}
              </p>
              <div className="inline-block bg-green-600 px-4 py-2 rounded-full font-semibold mb-5">
                Viral Score: {clip.viral_score}
                <p className="text-gray-400 mb-4">
                  Duration: {Math.round(clip.end - clip.start)}s
                </p>
              </div>

              <div className="mb-6">
                <h4 className="font-bold mb-3">
                  Suggested Titles
                </h4>

               {clip.titles?.map(
  (
    option: { title: string; score: number },
    i: number
  ) => (
    <div
      key={i}
      className="
        bg-gray-900
        border
        border-gray-800
        rounded-xl
        px-4
        py-3
        mb-2
      "
    >
      <div>{option.title}</div>

      <div className="text-sm text-green-400">
        Score: {option.score}/100
      </div>
    </div>
  )
)} 
            </div>

              <video
                controls
                className="w-full rounded-xl mb-6"
              >
                <source
                  src={`https://cliphunterai-backend.onrender.com${clip.clip}`}
                  type="video/mp4"
                />

                Your browser does not support video playback.
              </video>

              <div className="mb-6">
                {clip.hashtags?.map((tag: string) => (
                  <span
                  key={tag}
                  className="inline-block bg-gray-800 px-3 py-1 rounded-full mr-2 mb-2"
                >
                  {tag}
                </span>
              ))}
              </div>

              <div className="flex gap-4">

                <button
                  onClick={() => copyTags(clip.hashtags)}
                  className="bg-green-600 hover:bg-green-700 px-4 py-2 rounded-lg"
                >
                  Copy Hashtags
                </button>

                <a
                  href = {`https://cliphunterai-backend.onrender.com${clip.clip}`}
                  download
                  className="bg-blue-600 hover:bg-blue-700 px-4 py-2 rounded-lg"
                >
                  Download Clip
                </a>

              </div>

            </div>
          ))}

        </div>

      </section>

      {/* Pricing */}

      <section className="max-w-6xl mx-auto px-6 pb-24">

        <h2 className="text-4xl font-bold text-center mb-12">
          Pricing
        </h2>

        <div className="grid lg:grid-cols-3 md:grid-cols-2 gap-8">

          <div className="bg-white/5 border border-gray-800 rounded-3xl p-8">
            <h3 className="text-3xl font-bold mb-4">
              Free
            </h3>

            <p className="text-gray-400 mb-6">
              Perfect for trying ClipHunter.
            </p>

            <ul className="space-y-3">
              <li>✓ 3 clip generations per day</li>
              <li>✓ AI hashtag generation</li>
              <li>✓ Viral score</li>
            </ul>
          </div>

          <div className="bg-green-600 rounded-3xl p-8">
            <h3 className="text-3xl font-bold mb-4">
              Pro
            </h3>

            <p className="mb-6">
              Unlimited creator tools.
            </p>

            <ul className="space-y-3">
              <li>✓ Unlimited clips</li>
              <li>✓ Priority processing</li>
              <li>✓ History dashboard</li>
              <li>✓ Premium support</li>
            </ul>
          </div>

        </div>

      </section>

      {/* Footer */}

      <footer className="text-center py-10 border-t border-gray-800">

        <p className="text-gray-400">
          ClipHunter AI © 2026
        </p>

      </footer>

    </main>
  );
}