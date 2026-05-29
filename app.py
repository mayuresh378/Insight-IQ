import streamlit as st
from main import NewsletterGenerator
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="The Global AI Daily — AI-Powered Newspaper",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Inter:wght@300;400;500;600;700;800;900&display=swap');

* { margin:0; padding:0; box-sizing:border-box; }
html { scroll-behavior: smooth; }
body, .stApp, .block-container { background: transparent; }

/* ── Base ── */
.stApp {
    background: #04050b !important;
    font-family: 'Inter', -apple-system, sans-serif;
    color: rgba(255,255,255,0.92);
    overflow-x: hidden;
}
[data-testid="stAppViewContainer"] {
    background: transparent;
    position: relative;
}
.block-container {
    max-width: 100% !important;
    padding: 0 !important;
}
header[data-testid="stHeader"] { display: none; }
#MainMenu, .stAppDeployButton, footer[data-testid="stFooter"], .stActionButton { display: none !important; }

/* ── Ambient Background System ── */
.bg-orbs {
    position: fixed; inset: 0;
    pointer-events: none; z-index: 0; overflow: hidden;
}
.bg-orb {
    position: absolute; border-radius: 50%; filter: blur(120px); opacity: 0.85;
    animation: orbFloat 24s ease-in-out infinite;
}
.bg-orb-1 {
    width: 900px; height: 900px;
    background: radial-gradient(circle, rgba(79,145,255,0.22) 0%, transparent 55%);
    top: -220px; left: -140px;
}
.bg-orb-2 {
    width: 700px; height: 700px;
    background: radial-gradient(circle, rgba(173,85,255,0.18) 0%, transparent 52%);
    bottom: -220px; right: -150px;
    animation-delay: -9s;
}
.bg-orb-3 {
    width: 520px; height: 520px;
    background: radial-gradient(circle, rgba(72,165,255,0.16) 0%, transparent 60%);
    top: 35%; left: 65%;
    animation-delay: -12s;
}
.bg-orb-4 {
    width: 420px; height: 420px;
    background: radial-gradient(circle, rgba(136,84,208,0.14) 0%, transparent 60%);
    bottom: 20%; left: -70px;
    animation-delay: -4s;
}
@keyframes orbFloat {
    0%, 100% { transform: translate(0,0) scale(1); }
    33% { transform: translate(32px,-48px) scale(1.05); }
    66% { transform: translate(-28px,30px) scale(0.96); }
}

.bg-grid {
    position: fixed; inset: 0;
    pointer-events: none; z-index: 0;
    background-image:
        linear-gradient(rgba(255,255,255,0.008) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,0.008) 1px, transparent 1px);
    background-size: 140px 140px;
    opacity: 0.08;
}

.bg-flares {
    position: fixed; inset: 0; pointer-events: none; z-index: 0;
    background: radial-gradient(circle at 20% 15%, rgba(66,153,255,0.08), transparent 18%),
                radial-gradient(circle at 80% 10%, rgba(168,85,247,0.06), transparent 14%),
                radial-gradient(circle at 50% 75%, rgba(255,255,255,0.03), transparent 25%);
}

.content-layer {
    position: relative; z-index: 1;
}

/* ── Section Base ── */
.section {
    position: relative;
    z-index: 1;
    padding: 8rem 0;
}
.section-inner {
    max-width: 1240px;
    margin: 0 auto;
    padding: 0 2rem;
}
.section-contrast {
    background: radial-gradient(circle at top center, rgba(255,255,255,0.02), transparent 35%);
    overflow: hidden;
}

/* ── Typography ── */
.serif { font-family: 'DM Serif Display', Georgia, serif; }
.sans { font-family: 'Inter', -apple-system, sans-serif; }

.section-label {
    display: inline-flex; align-items: center; gap: 10px;
    font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.28em;
    color: rgba(255,255,255,0.38); font-weight: 600;
    margin-bottom: 1.5rem;
    padding: 0.45rem 1rem;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 999px;
    background: rgba(255,255,255,0.03);
}
.section-label-dot {
    width: 6px; height: 6px; border-radius: 50%;
    background: #7dd3fc;
    box-shadow: 0 0 18px rgba(125,211,252,0.4);
}

/* ── Glass System ── */
.glass {
    background: rgba(255,255,255,0.08);
    -webkit-backdrop-filter: blur(24px);
    backdrop-filter: blur(24px);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 28px;
    box-shadow: 0 40px 110px rgba(0,0,0,0.25);
    position: relative;
    overflow: hidden;
}
.glass::before {
    content: '';
    position: absolute; inset: 0;
    background: linear-gradient(180deg, rgba(255,255,255,0.12), rgba(255,255,255,0.02));
    pointer-events: none;
}
.glass::after {
    content: '';
    position: absolute; inset: 0;
    background: radial-gradient(circle at top left, rgba(255,255,255,0.24), transparent 20%);
    opacity: 0.35;
    pointer-events: none;
}
.glass-strong {
    background: rgba(255,255,255,0.1);
    border-color: rgba(255,255,255,0.18);
}

/* ── Hero ── */
.hero-section {
    min-height: 110vh;
    padding: 10rem 0 6rem;
    overflow: hidden;
}
.hero-splash {
    position: absolute; inset: 0;
    background: radial-gradient(circle at 18% 16%, rgba(79,145,255,0.22), transparent 16%),
                radial-gradient(circle at 82% 12%, rgba(168,85,247,0.18), transparent 15%),
                radial-gradient(circle at 52% 68%, rgba(255,255,255,0.04), transparent 22%);
    opacity: 0.95;
    pointer-events: none;
}
.hero-row {
    display: grid;
    grid-template-columns: minmax(320px, 1.2fr) minmax(320px, 0.85fr);
    gap: 4rem;
    align-items: center;
}
.hero-left {
    position: relative;
    z-index: 2;
}
.hero-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: clamp(4.8rem, 7vw, 8rem);
    line-height: 0.88;
    letter-spacing: -0.06em;
    color: #f9fafb;
    max-width: 11ch;
    text-shadow: 0 30px 80px rgba(5,15,30,0.45);
}
.hero-title-gradient {
    background: linear-gradient(120deg, #96cbff, #c084fc 55%, #ffffff 90%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    display: inline-block;
}
.hero-sub {
    font-size: 1.05rem;
    line-height: 1.95;
    color: rgba(255,255,255,0.76);
    margin-top: 2rem;
    max-width: 680px;
}
.hero-meta {
    display: flex; flex-wrap: wrap; gap: 1rem;
    margin-top: 3rem;
}
.hero-chip {
    display: inline-flex; align-items: center; gap: 0.5rem;
    padding: 0.9rem 1.25rem;
    border-radius: 999px;
    border: 1px solid rgba(255,255,255,0.14);
    background: rgba(255,255,255,0.06);
    color: rgba(255,255,255,0.82);
    font-size: 0.82rem;
    letter-spacing: 0.08em;
    backdrop-filter: blur(28px);
}
.hero-actions {
    display: flex; flex-wrap: wrap; gap: 1rem;
    margin-top: 3.5rem;
}
.hero-cta,
.hero-cta-secondary {
    display: inline-flex; align-items: center; justify-content: center;
    min-height: 62px;
    padding: 0 2rem;
    border-radius: 999px;
    font-weight: 700;
    letter-spacing: 0.05em;
    transition: transform 0.28s ease, box-shadow 0.28s ease, background 0.28s ease;
}
.hero-cta {
    background: linear-gradient(135deg, rgba(74,156,255,0.98), rgba(126,96,255,0.95));
    color: #fff;
    box-shadow: 0 18px 48px rgba(59,130,246,0.24);
    border: 1px solid rgba(255,255,255,0.12);
}
.hero-cta-secondary {
    background: rgba(255,255,255,0.06);
    color: rgba(255,255,255,0.88);
    border: 1px solid rgba(255,255,255,0.16);
}
.hero-cta:hover,
.hero-cta-secondary:hover {
    transform: translateY(-2px);
}
.hero-right {
    position: relative;
    display: flex;
    justify-content: flex-end;
}
.hero-card {
    position: relative;
    width: 100%;
    min-height: 560px;
    padding: 2.7rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 36px;
    box-shadow: 0 50px 120px rgba(0,0,0,0.32);
    backdrop-filter: blur(28px);
    overflow: hidden;
}
.hero-card::before {
    content: '';
    position: absolute; inset: -12px;
    background: linear-gradient(135deg, rgba(88,165,255,0.16), rgba(165,85,255,0.12));
    filter: blur(34px);
    opacity: 0.75;
    border-radius: 40px;
    z-index: -2;
}
.hero-card::after {
    content: '';
    position: absolute;
    width: 160px; height: 160px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(255,255,255,0.28), transparent 55%);
    top: 18%; right: -40px;
    filter: blur(44px);
    opacity: 0.65;
    z-index: -1;
}
.hero-card-header {
    display: flex; justify-content: space-between; align-items: flex-start;
    gap: 1rem;
}
.hero-card-badge {
    text-transform: uppercase;
    letter-spacing: 0.24em;
    font-size: 0.7rem;
    color: rgba(255,255,255,0.7);
}
.hero-card-label {
    font-size: 0.82rem;
    color: rgba(255,255,255,0.55);
}
.hero-card-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: clamp(2.6rem, 4vw, 3.6rem);
    line-height: 0.96;
    letter-spacing: -0.04em;
    color: #fff;
    margin: 1.4rem 0 1rem;
    max-width: 14rem;
}
.hero-card-copy {
    color: rgba(255,255,255,0.78);
    line-height: 1.85;
    font-size: 0.97rem;
    max-width: 34rem;
}
.hero-card-meta {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1rem;
    margin-top: 2.5rem;
}
.hero-card-stat {
    padding: 1.35rem 1.25rem;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 22px;
}
.hero-card-stat-value {
    font-size: 1.5rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: 0.35rem;
}
.hero-card-stat-label {
    font-size: 0.78rem;
    color: rgba(255,255,255,0.55);
    letter-spacing: 0.18em;
    text-transform: uppercase;
}
.hero-floating-badge {
    position: absolute;
    padding: 0.8rem 1.45rem;
    border-radius: 999px;
    border: 1px solid rgba(255,255,255,0.14);
    background: rgba(255,255,255,0.06);
    color: rgba(255,255,255,0.78);
    backdrop-filter: blur(24px);
    box-shadow: 0 24px 60px rgba(0,0,0,0.22);
    font-size: 0.78rem;
    letter-spacing: 0.12em;
}
.hero-floating-badge strong {
    color: #80c7ff;
}
.hero-scroll-indicator {
    position: absolute; bottom: 2.8rem; left: 50%; transform: translateX(-50%);
    display: flex; flex-direction: column; align-items: center; gap: 0.75rem;
    color: rgba(255,255,255,0.24); font-size: 0.7rem; letter-spacing: 0.2em;
    text-transform: uppercase;
}
.hero-scroll-arrow {
    width: 18px; height: 28px;
    border: 1.5px solid rgba(255,255,255,0.22);
    border-radius: 12px;
    position: relative;
}
.hero-scroll-arrow::after {
    content: '';
    position: absolute; top: 6px; left: 50%; transform: translateX(-50%);
    width: 2px; height: 8px;
    background: rgba(255,255,255,0.4);
    border-radius: 1px;
    animation: scrollDown 2s ease-in-out infinite;
}
@keyframes scrollDown {
    0%, 100% { transform: translateY(0); opacity: 1; }
    50% { transform: translateY(8px); opacity: 0.3; }
}

/* ── Feature Showcase ── */
.features-section {
    padding-top: 7rem;
}
.features-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 2rem;
}
.feature-card {
    display: grid;
    grid-template-columns: 1.2fr 0.8fr;
    gap: 2rem;
    align-items: center;
    padding: 2.5rem;
    border-radius: 34px;
    position: relative;
}
.feature-card.reversed {
    grid-template-columns: 0.9fr 1.1fr;
}
.feature-content {
    position: relative; z-index: 2;
}
.feature-label {
    font-size: 0.75rem;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: rgba(255,255,255,0.55);
    margin-bottom: 1rem;
}
.feature-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: clamp(2.2rem, 3.2vw, 3rem);
    line-height: 1.05;
    color: #fff;
    margin-bottom: 1.25rem;
}
.feature-desc {
    font-size: 1rem;
    line-height: 1.85;
    color: rgba(255,255,255,0.72);
    margin-bottom: 1.7rem;
    max-width: 42rem;
}
.feature-list li {
    color: rgba(255,255,255,0.68);
}
.feature-visual {
    position: relative;
    min-height: 320px;
}
.feature-glass-box {
    padding: 2rem;
    height: 100%;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 28px;
    backdrop-filter: blur(24px);
}
.feature-visual-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 1rem;
    color: rgba(255,255,255,0.76);
    margin-bottom: 1.1rem;
}
.feature-visual-line {
    height: 3px;
    background: rgba(255,255,255,0.08);
    border-radius: 999px;
    margin-bottom: 0.9rem;
    position: relative;
    overflow: hidden;
}
.feature-visual-line::after {
    content: '';
    position: absolute; inset: 0;
    background: linear-gradient(90deg, transparent, rgba(79,144,255,0.48), transparent);
    animation: shimmer 3.5s ease-in-out infinite;
}

/* ── Market Intelligence ── */
.market-section {
    padding: 8rem 0;
}
.market-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
}
.market-panel {
    padding: 2.5rem;
    border-radius: 32px;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.14);
    backdrop-filter: blur(24px);
    position: relative;
}
.market-panel::before {
    content: '';
    position: absolute; inset: 0;
    background: radial-gradient(circle at top right, rgba(96,165,255,0.12), transparent 25%);
    pointer-events: none;
}
.market-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 2.4rem;
    color: #fff;
    margin-bottom: 1rem;
}
.market-copy {
    color: rgba(255,255,255,0.74);
    line-height: 1.85;
    font-size: 1rem;
    margin-bottom: 1.8rem;
}
.market-badge {
    display: inline-flex;
    padding: 0.75rem 1.2rem;
    border-radius: 999px;
    background: rgba(255,255,255,0.08);
    color: rgba(255,255,255,0.78);
    font-size: 0.8rem;
    letter-spacing: 0.12em;
}
.market-pill {
    display: inline-flex; align-items: center; gap: 0.55rem;
    margin-top: 1rem;
    padding: 0.85rem 1rem;
    border-radius: 999px;
    background: rgba(96,165,255,0.12);
    color: #dbeafe;
    font-size: 0.82rem;
}

/* ── Workflow */
.how-section {
    padding-bottom: 8rem;
}
.how-steps {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 1.5rem;
    align-items: stretch;
}
.how-step {
    padding: 2rem;
    border-radius: 28px;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.14);
    backdrop-filter: blur(24px);
}
.how-step-num {
    width: 48px; height: 48px;
    display: grid; place-items: center;
    border-radius: 50%;
    background: rgba(79,145,255,0.16);
    color: #fff;
    font-weight: 700;
    margin-bottom: 1.25rem;
}
.how-step-title {
    font-size: 1.05rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: 0.75rem;
}
.how-step-desc {
    font-size: 0.92rem;
    line-height: 1.75;
    color: rgba(255,255,255,0.72);
}

/* ── Output preview */
.preview-section {
    padding: 8rem 0;
}
.preview-card {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
    align-items: stretch;
}
.preview-artifact {
    position: relative;
    border-radius: 36px;
    overflow: hidden;
    min-height: 520px;
    background: linear-gradient(180deg, rgba(14,20,43,0.95), rgba(10,12,19,0.86));
    border: 1px solid rgba(255,255,255,0.18);
    box-shadow: 0 55px 120px rgba(0,0,0,0.28);
}
.preview-artifact::before {
    content: '';
    position: absolute;
    inset: 0;
    background: radial-gradient(circle at 20% 20%, rgba(79,145,255,0.12), transparent 20%),
                radial-gradient(circle at 75% 15%, rgba(168,85,247,0.10), transparent 17%);
    pointer-events: none;
}
.preview-artifact-inner {
    position: relative;
    padding: 2.5rem;
    height: 100%;
}
.preview-artifact-tag {
    text-transform: uppercase;
    letter-spacing: 0.22em;
    color: rgba(255,255,255,0.6);
    font-size: 0.72rem;
    margin-bottom: 1.25rem;
}
.preview-artifact-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 2.6rem;
    margin-bottom: 1.1rem;
    line-height: 1.02;
    color: #fff;
}
.preview-artifact-copy {
    color: rgba(255,255,255,0.72);
    line-height: 1.9;
    font-size: 1rem;
    max-width: 34rem;
}
.preview-notes {
    display: grid;
    gap: 1rem;
    margin-top: 2rem;
}
.preview-note {
    padding: 1rem 1.1rem;
    border-radius: 18px;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.14);
}
.preview-note strong {
    display: block;
    margin-bottom: 0.5rem;
    color: #fff;
}
.preview-note span {
    color: rgba(255,255,255,0.72);
    font-size: 0.92rem;
}

/* ── Output Body */
.output-card {
    margin-top: 1.5rem;
    border-radius: 34px;
    overflow: hidden;
    position: relative;
    box-shadow: 0 40px 120px rgba(0,0,0,0.28);
}
.output-card::before {
    content: '';
    position: absolute; inset: 0;
    background: linear-gradient(180deg, rgba(255,255,255,0.05), transparent 40%);
    pointer-events: none;
}
.output-header {
    padding: 1.4rem 2rem;
    border-bottom: 1px solid rgba(255,255,255,0.08);
    display: flex; align-items: center; justify-content: space-between;
}
.output-header h3 {
    font-size: 0.8rem; font-weight: 600; color: rgba(255,255,255,0.45);
    margin: 0;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}
.output-body {
    padding: 3rem;
    max-width: 760px;
    margin: 0 auto;
    background: rgba(5,10,20,0.85);
}
.output-body h1,
.output-body h2,
.output-body h3 {
    color: #fff;
}
.output-body h1 {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 2.2rem;
    margin: 2rem 0 1rem;
}
.output-body h2 {
    font-size: 1.4rem;
    margin: 1.8rem 0 1rem;
}
.output-body p,
.output-body li,
.output-body blockquote {
    color: rgba(255,255,255,0.78);
}

/* ── Button Styling */
.stButton>button {
    border-radius: 999px !important;
    font-family: Inter !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    padding: 0.85rem 1.9rem !important;
    min-height: 56px !important;
    letter-spacing: 0.03em !important;
    transition: all 0.28s ease !important;
}
.stButton>button[kind="primary"] {
    background: linear-gradient(135deg, rgba(74,156,255,0.96), rgba(139,92,246,0.92)) !important;
    color: #fff !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    box-shadow: 0 18px 42px rgba(59,130,246,0.24) !important;
}
.stButton>button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
}
.stButton>button[kind="secondary"] {
    background: rgba(255,255,255,0.06) !important;
    color: rgba(255,255,255,0.88) !important;
    border: 1px solid rgba(255,255,255,0.14) !important;
}

/* ── Responsive ── */
@media (max-width: 1200px) {
    .hero-row { grid-template-columns: 1fr; }
    .hero-right { justify-content: center; }
    .feature-card, .preview-card { grid-template-columns: 1fr; }
    .hero-card-meta { grid-template-columns: 1fr; }
    .market-grid { grid-template-columns: 1fr; }
    .how-steps { grid-template-columns: 1fr 1fr; }
}
@media (max-width: 860px) {
    .section-inner { padding: 0 1.5rem; }
    .hero-title { font-size: clamp(3.5rem, 12vw, 5rem); }
    .hero-actions { flex-direction: column; align-items: stretch; }
    .hero-card { min-height: auto; }
    .feature-card { padding: 2rem; }
    .market-panel, .how-step, .preview-artifact { padding: 1.8rem; }
    .how-steps { grid-template-columns: 1fr; }
}
@media (max-width: 640px) {
    .hero-sub { font-size: 0.98rem; line-height: 1.9; }
    .hero-card-title { font-size: 2.4rem; }
    .section { padding: 5rem 0; }
    .output-body { padding: 2rem; }
}

/* ═══════════════════════════════════
   SECTION 3 — STATISTICS
   ═══════════════════════════════════ */
.stats-section {
    padding: 6rem 0;
    position: relative;
}
.stats-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1.5rem;
}
.stat-card {
    padding: 2.5rem 2rem;
    text-align: center;
    position: relative;
    transition: all 0.4s ease;
}
.stat-card:hover {
    transform: translateY(-4px);
    border-color: rgba(59,130,246,0.12);
}
.stat-icon {
    font-size: 1.5rem; margin-bottom: 1rem;
}
.stat-value {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 2.5rem; font-weight: 400; color: #fff;
    margin-bottom: 0.25rem; letter-spacing: -0.5px;
}
.stat-label {
    font-size: 0.8rem; color: rgba(255,255,255,0.3);
    line-height: 1.5;
}

/* ═══════════════════════════════════
   SECTION 4 — HOW IT WORKS
   ═══════════════════════════════════ */
.how-section {
    padding: 8rem 0;
    position: relative;
}
.how-header {
    text-align: center; margin-bottom: 4rem;
}
.how-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 2.8rem; color: #fff; letter-spacing: -0.8px;
    margin-bottom: 1rem;
}
.how-sub {
    font-size: 1rem; color: rgba(255,255,255,0.35);
    max-width: 500px; margin: 0 auto;
}
.how-steps {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1.5rem;
    position: relative;
}
.how-steps::before {
    content: '';
    position: absolute; top: 2.5rem; left: 10%; right: 10%;
    height: 1px;
    background: linear-gradient(90deg, rgba(59,130,246,0.3), rgba(139,92,246,0.3));
}
.how-step {
    padding: 2rem;
    text-align: center;
    position: relative;
    transition: all 0.4s ease;
}
.how-step:hover {
    transform: translateY(-4px);
    border-color: rgba(59,130,246,0.1);
}
.how-step-num {
    width: 48px; height: 48px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    margin: 0 auto 1.25rem;
    font-size: 0.9rem; font-weight: 700; color: #fff;
    background: linear-gradient(135deg, rgba(59,130,246,0.2), rgba(139,92,246,0.2));
    border: 1px solid rgba(255,255,255,0.06);
    position: relative;
    z-index: 1;
}
.how-step-title {
    font-size: 1rem; font-weight: 600; color: #fff;
    margin-bottom: 0.5rem;
}
.how-step-desc {
    font-size: 0.8rem; line-height: 1.6;
    color: rgba(255,255,255,0.35);
}

/* ═══════════════════════════════════
   SECTION 5 — TOOL / GENERATOR
   ═══════════════════════════════════ */
.tool-section {
    padding: 6rem 0;
    position: relative;
}
.tool-section-grid {
    display: grid;
    grid-template-columns: 1.05fr 1.35fr;
    gap: 3rem;
    align-items: start;
}
.tool-header {
    text-align: center;
    margin-bottom: 3rem;
}
.tool-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: clamp(2.2rem, 3vw, 2.8rem);
    color: #fff;
    letter-spacing: -0.04em;
    margin-bottom: 1.2rem;
    background: linear-gradient(135deg, #fff, rgba(255,255,255,0.85));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.tool-sub {
    font-size: 1rem;
    color: rgba(255,255,255,0.55);
    line-height: 1.8;
}

/* Command Bar */
.command-card {
    padding: 2rem;
    margin-bottom: 2rem;
    position: relative;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 28px;
    backdrop-filter: blur(24px);
    box-shadow: 0 30px 80px rgba(0,0,0,0.2), 0 0 40px rgba(79,145,255,0.08);
}
.command-card::before {
    content: '';
    position: absolute; inset: 0;
    background: linear-gradient(135deg, rgba(88,165,255,0.08), rgba(165,85,255,0.06));
    border-radius: 28px;
    opacity: 0.4;
    pointer-events: none;
}
.command-row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
}
.command-input-wrap {
    flex: 1;
    position: relative;
}
.command-input-wrap .stTextInput>div>div {
    background: rgba(255,255,255,0.05) !important;
    border: 1.5px solid rgba(255,255,255,0.12) !important;
    border-radius: 18px !important;
    min-height: 56px !important;
    padding: 0 1.5rem !important;
    transition: all 0.35s cubic-bezier(0.4,0,0.2,1) !important;
    box-shadow: inset 0 0 20px rgba(0,0,0,0.1), 0 0 0 0 rgba(79,145,255,0) !important;
}
.command-input-wrap .stTextInput>div>div:focus-within {
    border-color: rgba(79,145,255,0.4) !important;
    box-shadow: inset 0 0 20px rgba(0,0,0,0.1), 0 0 0 4px rgba(79,145,255,0.15) !important;
    background: rgba(255,255,255,0.08) !important;
}
.command-input-wrap input {
    color: #fff !important;
    font-family: Inter !important;
    font-size: 0.95rem !important;
    font-weight: 400 !important;
}
.command-input-wrap input::placeholder {
    color: rgba(255,255,255,0.25) !important;
}

.stButton>button {
    border-radius: 18px !important;
    font-family: Inter !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    padding: 0 2rem !important;
    min-height: 56px !important;
    letter-spacing: 0.04em !important;
    transition: all 0.35s cubic-bezier(0.4,0,0.2,1) !important;
}
.stButton>button[kind="primary"] {
    background: linear-gradient(135deg, rgba(79,145,255,0.95), rgba(126,96,255,0.92)) !important;
    color: #fff !important;
    border: 1px solid rgba(255,255,255,0.14) !important;
    box-shadow: 0 20px 48px rgba(59,130,246,0.25), 0 0 24px rgba(79,145,255,0.12) !important;
}
.stButton>button[kind="primary"]:hover {
    box-shadow: 0 28px 60px rgba(59,130,246,0.35), 0 0 32px rgba(79,145,255,0.18) !important;
    transform: translateY(-3px) !important;
}
.stButton>button[kind="primary"]:active {
    transform: translateY(-1px) !important;
}

/* Quick Start */
.quick-label {
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 0.18em;
    color: rgba(255,255,255,0.3);
    font-weight: 700;
    margin-bottom: 1rem;
    text-align: center;
}
.quick-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
    margin-bottom: 2rem;
}
.quick-grid .stButton>button[kind="secondary"] {
    background: rgba(255,255,255,0.04) !important;
    color: rgba(255,255,255,0.65) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 16px !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    padding: 0.75rem 1rem !important;
    min-height: auto !important;
    height: auto !important;
    line-height: 1.4 !important;
    transition: all 0.35s ease !important;
    backdrop-filter: blur(12px) !important;
    box-shadow: 0 4px 16px rgba(0,0,0,0.1) !important;
}
.quick-grid .stButton>button[kind="secondary"]:hover {
    border-color: rgba(79,145,255,0.25) !important;
    background: rgba(79,145,255,0.12) !important;
    color: #fff !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(0,0,0,0.15), 0 0 20px rgba(79,145,255,0.1) !important;
}

/* Settings row */
.settings-row {
    display: flex;
    gap: 1rem;
    justify-content: flex-start;
    flex-wrap: wrap;
    margin-bottom: 1.5rem;
}
.settings-row .stNumberInput,
.settings-row .stSelectbox {
    flex: 0 1 auto;
    min-width: 160px;
}
.settings-row .stNumberInput>div>div,
.settings-row .stSelectbox>div>div {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 14px !important;
    min-height: 44px !important;
    transition: all 0.3s ease !important;
}
.settings-row .stNumberInput>div>div:focus-within,
.settings-row .stSelectbox>div>div:focus-within {
    border-color: rgba(79,145,255,0.3) !important;
    background: rgba(255,255,255,0.08) !important;
}
.settings-row .stNumberInput input,
.settings-row .stSelectbox select,
.settings-row .stSelectbox div {
    color: rgba(255,255,255,0.72) !important;
    font-family: Inter !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
}
.settings-row label {
    font-family: Inter !important;
    font-size: 0.7rem !important;
    color: rgba(255,255,255,0.4) !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    font-weight: 600 !important;
}

/* Output */
.output-card {
    margin-top: 2rem;
    border-radius: 32px;
    overflow: hidden;
    position: relative;
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.14);
    backdrop-filter: blur(28px);
    box-shadow: 0 50px 120px rgba(0,0,0,0.3), 0 0 60px rgba(79,145,255,0.1);
}
.output-card::before {
    content: '';
    position: absolute; inset: 0;
    background: linear-gradient(135deg, rgba(79,145,255,0.08), rgba(168,85,247,0.06));
    pointer-events: none;
}
.output-card::after {
    content: '';
    position: absolute; top: 0; left: 0; right: 0;
    height: 1.5px;
    background: linear-gradient(90deg, transparent, rgba(79,145,255,0.3), transparent);
    pointer-events: none;
}
.output-header {
    padding: 1.8rem 2.5rem;
    border-bottom: 1px solid rgba(255,255,255,0.08);
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: rgba(255,255,255,0.03);
}
.output-header h3 {
    font-size: 0.72rem;
    font-weight: 700;
    color: rgba(255,255,255,0.5);
    letter-spacing: 0.18em;
    text-transform: uppercase;
    margin: 0;
}
.output-header span {
    font-size: 0.65rem !important;
    color: rgba(255,255,255,0.2) !important;
}

.output-body {
    padding: 3.5rem;
    max-width: none;
    background: rgba(5,10,20,0.45);
    min-height: 400px;
    color: rgba(255,255,255,0.65);
    font-size: 0.95rem;
    line-height: 1.85;
}
.output-body h1 {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 2.4rem;
    color: #fff;
    line-height: 1.05;
    margin: 2rem 0 1rem;
    letter-spacing: -0.04em;
    font-weight: 400;
}
.output-body h2 {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 1.5rem;
    color: #f0f9ff;
    margin: 2.5rem 0 1rem;
    font-weight: 400;
    padding-bottom: 0.75rem;
    border-bottom: 2px solid rgba(79,145,255,0.2);
}
.output-body h3 {
    font-size: 1rem;
    font-weight: 600;
    margin: 1.5rem 0 0.75rem;
    color: rgba(255,255,255,0.8);
}
.output-body p {
    font-size: 0.95rem;
    line-height: 1.85;
    color: rgba(255,255,255,0.62);
    margin-bottom: 1.2rem;
}
.output-body blockquote {
    border-left: 3px solid rgba(79,145,255,0.3);
    padding: 1rem 1.5rem;
    margin: 1.5rem 0;
    background: rgba(79,145,255,0.05);
    border-radius: 0 12px 12px 0;
    color: rgba(255,255,255,0.5);
    font-style: italic;
    font-size: 0.92rem;
}
.output-body hr {
    border: none;
    border-top: 1px solid rgba(255,255,255,0.06);
    margin: 2.5rem 0;
}
.output-body ul,
.output-body ol {
    padding-left: 1.75rem;
    margin-bottom: 1.5rem;
}
.output-body li {
    font-size: 0.95rem;
    line-height: 1.8;
    color: rgba(255,255,255,0.58);
    margin-bottom: 0.5rem;
}
.output-body strong {
    color: rgba(255,255,255,0.88);
    font-weight: 600;
}
.output-body a {
    color: #60a5fa;
    text-decoration: none;
    transition: color 0.3s ease;
}
.output-body a:hover {
    color: #93c5fd;
}

.stDownloadButton {
    margin-top: 2rem !important;
}
.stDownloadButton>button {
    background: rgba(79,145,255,0.1) !important;
    border: 1.5px solid rgba(79,145,255,0.25) !important;
    border-radius: 16px !important;
    color: #60a5fa !important;
    font-family: Inter !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    padding: 0.85rem 2rem !important;
    width: 100% !important;
    transition: all 0.35s ease !important;
    box-shadow: 0 8px 20px rgba(79,145,255,0.08) !important;
}
.stDownloadButton>button:hover {
    border-color: rgba(79,145,255,0.4) !important;
    background: rgba(79,145,255,0.15) !important;
    color: #93c5fd !important;
    box-shadow: 0 12px 32px rgba(79,145,255,0.15) !important;
    transform: translateY(-2px) !important;
}
}

/* Alerts */
.stAlert {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.06) !important;
    border-radius: 14px !important;
}
.stAlert p { color: rgba(255,255,255,0.6) !important; }
.stSpinner > div > div {
    border-color: rgba(59,130,246,0.3) rgba(59,130,246,0.1) rgba(59,130,246,0.1) rgba(59,130,246,0.1) !important;
}

/* ═══════════════════════════════════
   SECTION 6 — TESTIMONIALS
   ═══════════════════════════════════ */
.testimonials-section {
    padding: 6rem 0;
}
.testimonials-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
}
.testimonial-card {
    padding: 2rem;
    position: relative;
    transition: all 0.4s ease;
}
.testimonial-card:hover {
    transform: translateY(-4px);
    border-color: rgba(59,130,246,0.1);
}
.testimonial-quote {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 1.1rem; line-height: 1.6;
    color: rgba(255,255,255,0.7);
    margin-bottom: 1.5rem; font-style: italic;
}
.testimonial-author {
    display: flex; align-items: center; gap: 12px;
}
.testimonial-avatar {
    width: 36px; height: 36px; border-radius: 50%;
    background: linear-gradient(135deg, rgba(59,130,246,0.3), rgba(139,92,246,0.3));
    display: flex; align-items: center; justify-content: center;
    font-size: 0.75rem; font-weight: 600; color: #fff;
}
.testimonial-name {
    font-size: 0.85rem; font-weight: 600; color: rgba(255,255,255,0.6);
}
.testimonial-role {
    font-size: 0.7rem; color: rgba(255,255,255,0.25);
}

/* ═══════════════════════════════════
   SECTION 7 — CTA
   ═══════════════════════════════════ */
.cta-section {
    padding: 8rem 0;
    position: relative;
    overflow: hidden;
}
.cta-section::before {
    content: '';
    position: absolute; top: 50%; left: 50%; transform: translate(-50%,-50%);
    width: 800px; height: 500px;
    background: radial-gradient(ellipse 50% 50% at center, rgba(59,130,246,0.06) 0%, transparent 70%);
    pointer-events: none;
}
.cta-content {
    text-align: center;
    position: relative;
    z-index: 1;
}
.cta-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 3.5rem; line-height: 1.08; color: #fff;
    letter-spacing: -1px; margin-bottom: 1.25rem;
}
.cta-title em {
    font-style: italic;
    background: linear-gradient(135deg, #60a5fa, #a78bfa);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
.cta-sub {
    font-size: 1rem; color: rgba(255,255,255,0.35);
    margin-bottom: 2rem; max-width: 480px; margin-left: auto; margin-right: auto;
}
.cta-btn {
    display: inline-flex; align-items: center; gap: 10px;
    padding: 1rem 2.5rem;
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    color: #fff; font-weight: 600; font-size: 1rem;
    border-radius: 14px; border: none;
    cursor: pointer; text-decoration: none;
    transition: all 0.3s ease;
    box-shadow: 0 4px 25px rgba(59,130,246,0.2);
    font-family: Inter;
}
.cta-btn:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 40px rgba(59,130,246,0.35);
}

/* ═══════════════════════════════════
   FOOTER
   ═══════════════════════════════════ */
.footer-section {
    padding: 3rem 0;
    border-top: 1px solid rgba(255,255,255,0.03);
}
.footer-inner {
    display: flex; align-items: center; justify-content: space-between;
}
.footer-brand {
    font-family: 'DM Serif Display', Georgia, serif;
    color: rgba(255,255,255,0.3); font-size: 0.9rem;
}
.footer-links {
    display: flex; gap: 2rem;
}
.footer-link {
    font-size: 0.75rem; color: rgba(255,255,255,0.2);
    text-decoration: none; transition: color 0.3s;
}
.footer-link:hover { color: rgba(255,255,255,0.5); }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(8,8,14,0.98), rgba(4,5,11,0.98)) !important;
    border-right: 1px solid rgba(255,255,255,0.06) !important;
    -webkit-backdrop-filter: blur(32px) !important;
    backdrop-filter: blur(32px) !important;
    box-shadow: -8px 0 32px rgba(0,0,0,0.2) !important;
}
[data-testid="stSidebar"] .stMarkdown h3 {
    font-family: Inter !important;
    font-size: 0.68rem !important;
    text-transform: uppercase;
    letter-spacing: 0.18em;
    color: rgba(255,255,255,0.4);
    font-weight: 700 !important;
    margin-top: 0 !important;
    margin-bottom: 1.25rem !important;
}
[data-testid="stSidebar"] label {
    font-family: Inter !important;
    font-size: 0.8rem !important;
    color: rgba(255,255,255,0.45) !important;
    font-weight: 600 !important;
    letter-spacing: 0.05em !important;
    margin-bottom: 0.6rem !important;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.05) !important;
    margin: 1.5rem 0 !important;
}
[data-testid="stSidebar"] .stTextInput>div>div {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 14px !important;
    min-height: 44px !important;
    padding: 0 1rem !important;
    transition: all 0.3s ease !important;
}
[data-testid="stSidebar"] .stTextInput>div>div:focus-within {
    border-color: rgba(79,145,255,0.3) !important;
    background: rgba(255,255,255,0.08) !important;
    box-shadow: 0 0 0 3px rgba(79,145,255,0.1) !important;
}
[data-testid="stSidebar"] .stTextInput input {
    color: rgba(255,255,255,0.75) !important;
    font-size: 0.85rem !important;
    font-family: Inter !important;
}
[data-testid="stSidebar"] .stTextInput input::placeholder {
    color: rgba(255,255,255,0.2) !important;
}

/* ── Responsive ── */
@media (max-width: 1024px) {
    .hero-row { grid-template-columns: 1fr; gap: 2rem; }
    .hero-title { font-size: 2.8rem; }
    .hero-right { max-width: 500px; margin: 0 auto; }
    .feature-card { grid-template-columns: 1fr; }
    .feature-card.reversed { direction: ltr; }
    .stats-grid { grid-template-columns: repeat(2, 1fr); }
    .how-steps { grid-template-columns: repeat(2, 1fr); }
    .how-steps::before { display: none; }
    .testimonials-grid { grid-template-columns: 1fr; }
    .quick-grid { grid-template-columns: repeat(2, 1fr); }
    .tool-section-grid { grid-template-columns: 1fr; }
}
@media (max-width: 768px) {
    .hero-title { font-size: 2rem; }
    .section-inner { padding: 0 1.25rem; }
    .feature-card { padding: 1.5rem; }
    .stats-grid { grid-template-columns: 1fr; }
    .how-steps { grid-template-columns: 1fr; }
    .cta-title { font-size: 2.2rem; }
    .footer-inner { flex-direction: column; gap: 1rem; text-align: center; }
    .quick-grid { grid-template-columns: 1fr; }
    .command-row { flex-direction: column; }
    .output-body { padding: 1.5rem; }
    .settings-row { flex-direction: column; align-items: stretch; }
}
</style>
""", unsafe_allow_html=True)

# ── Ambient Background ──
st.markdown("""
<div class="bg-orbs">
    <div class="bg-orb bg-orb-1"></div>
    <div class="bg-orb bg-orb-2"></div>
    <div class="bg-orb bg-orb-3"></div>
    <div class="bg-orb bg-orb-4"></div>
</div>
<div class="bg-grid"></div>
<div class="bg-flares"></div>
<div class="content-layer">
""", unsafe_allow_html=True)

# ════════════════════════════════════════════
# HERO
# ════════════════════════════════════════════
st.markdown("""
<section class="section hero-section">
    <div class="hero-splash"></div>
    <div class="section-inner">
        <div class="hero-row">
            <div class="hero-left">
                <div class="section-label">
                    <span class="section-label-dot"></span>
                    Premium AI Media
                </div>
                <h1 class="hero-title">
                    Cinematic AI Journalism<br>
                    for the <span class="hero-title-gradient">world’s smartest newsroom</span>
                </h1>
                <p class="hero-sub">
                    Generate fully formed newspaper editions with layered research, market intelligence, and editorial storytelling built for ambitious teams and premium products.
                </p>
                <div class="hero-meta">
                    <span class="hero-chip">Live research engine</span>
                    <span class="hero-chip">Editorial structure</span>
                    <span class="hero-chip">Cinematic storytelling</span>
                </div>
                <div class="hero-actions">
                    <a href="#generator" class="hero-cta">Generate Your Edition</a>
                    <a href="#features" class="hero-cta-secondary">Explore the newsroom</a>
                </div>
            </div>
            <div class="hero-right">
                <div class="hero-card">
                    <div class="hero-card-header">
                        <div>
                            <div class="hero-card-badge">AI Edition Preview</div>
                            <div class="hero-card-label">The Global AI Daily</div>
                        </div>
                        <div class="hero-card-badge">Research · Market · Narrative</div>
                    </div>
                    <div>
                        <div class="hero-card-title">The Intelligence Revolution Accelerates</div>
                        <div class="hero-card-copy">A premium editorial preview that blends current market momentum, AI breakthroughs, and expert analysis into a cinematic start-of-edition story.</div>
                    </div>
                    <div class="hero-card-meta">
                        <div class="hero-card-stat">
                            <span class="hero-card-stat-value">8</span>
                            <span class="hero-card-stat-label">Sections</span>
                        </div>
                        <div class="hero-card-stat">
                            <span class="hero-card-stat-value">70B</span>
                            <span class="hero-card-stat-label">Parameters</span>
                        </div>
                        <div class="hero-card-stat">
                            <span class="hero-card-stat-value">2K+</span>
                            <span class="hero-card-stat-label">Words</span>
                        </div>
                    </div>
                    <div class="hero-card-copy" style="margin-top:1.8rem;color:rgba(255,255,255,0.73);">
                        Designed to feel like a flagship media launch, this edition preview combines premium layout, glowing accents, and editorial depth.
                    </div>
                </div>
                <div class="hero-floating-badge" style="top: 14%; right: -28px;">
                    <strong>◆</strong> Cinematic depth
                </div>
                <div class="hero-floating-badge" style="bottom: 18%; left: -30px;">
                    <strong>◆</strong> Layered glass
                </div>
            </div>
        </div>
    </div>
    <div class="hero-scroll-indicator">
        <div class="hero-scroll-arrow"></div>
        SCROLL
    </div>
</section>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════
# FEATURES
# ════════════════════════════════════════════
st.markdown("""
<section class="section features-section" id="features">
    <div class="section-inner">
        <div style="text-align:center;margin-bottom:4rem">
            <div class="section-label">
                <span class="section-label-dot"></span>
                Capabilities
            </div>
            <h2 class="how-title">Editorial Intelligence<br>Redesigned</h2>
        </div>
        <div class="features-grid">
            <!-- Feature 1 -->
            <div class="glass feature-card">
                <div class="feature-content">
                    <div class="feature-label">Real-time Research</div>
                    <h3 class="feature-title">Live Web Intelligence<br><em>at Your Command</em></h3>
                    <p class="feature-desc">Firecrawl-powered search engine delivers the most relevant and current information on any topic — instantly.</p>
                    <ul class="feature-list">
                        <li>Multi-source research aggregation</li>
                        <li>Smart ranking and relevance scoring</li>
                        <li>Time-range filtered discovery</li>
                    </ul>
                </div>
                <div class="feature-visual">
                    <div class="feature-glass-box">
                        <div class="feature-visual-title">Live Research Feed</div>
                        <div class="feature-visual-line"></div>
                        <div class="feature-visual-line"></div>
                        <div class="feature-visual-line"></div>
                        <div class="feature-visual-line"></div>
                        <div class="feature-visual-line"></div>
                        <div style="display:flex;gap:0.5rem;margin-top:1rem;align-items:center">
                            <span style="font-size:0.65rem;color:rgba(255,255,255,0.2)">◆ 8 sources</span>
                            <span style="font-size:0.65rem;color:rgba(255,255,255,0.2)">◆ Real-time</span>
                            <span style="font-size:0.65rem;color:#60a5fa">● Live</span>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Feature 2 -->
            <div class="glass feature-card reversed">
                <div class="feature-content">
                    <div class="feature-label">Frontier Intelligence</div>
                    <h3 class="feature-title">70B-Parameter<br><em>Language Mastery</em></h3>
                    <p class="feature-desc">Powered by Nebius AI's Llama 3.3 70B — a model capable of nuanced analysis, structured journalism, and long-form composition.</p>
                    <ul class="feature-list">
                        <li>Premium editorial tone and structure</li>
                        <li>Multi-section newspaper format</li>
                        <li>1500-2500 words per edition</li>
                    </ul>
                </div>
                <div class="feature-visual">
                    <div class="feature-glass-box">
                        <div class="feature-visual-title">Model Intelligence</div>
                        <div style="display:flex;gap:1rem;margin-top:0.5rem">
                            <div style="flex:1">
                                <div style="font-size:2rem;font-weight:700;color:#fff;font-family:'DM Serif Display',serif">70B</div>
                                <div style="font-size:0.65rem;color:rgba(255,255,255,0.2)">Parameters</div>
                            </div>
                            <div style="flex:1">
                                <div style="font-size:2rem;font-weight:700;color:#fff;font-family:'DM Serif Display',serif">128K</div>
                                <div style="font-size:0.65rem;color:rgba(255,255,255,0.2)">Context Window</div>
                            </div>
                            <div style="flex:1">
                                <div style="font-size:2rem;font-weight:700;color:#fff;font-family:'DM Serif Display',serif">2K+</div>
                                <div style="font-size:0.65rem;color:rgba(255,255,255,0.2)">Words/Output</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Feature 3 -->
            <div class="glass feature-card">
                <div class="feature-content">
                    <div class="feature-label">Editorial Design</div>
                    <h3 class="feature-title">Newspaper-Grade<br><em>Storytelling</em></h3>
                    <p class="feature-desc">Every edition follows a professional newspaper structure: top story, analysis, briefing, expert commentary, market impact, and more.</p>
                    <ul class="feature-list">
                        <li>TOP STORY — lead editorial feature</li>
                        <li>IN-DEPTH ANALYSIS — expert breakdown</li>
                        <li>MARKET IMPACT — financial implications</li>
                        <li>EDITORIAL ANALYSIS — informed perspective</li>
                    </ul>
                </div>
                <div class="feature-visual">
                    <div class="feature-glass-box">
                        <div class="feature-visual-title">Edition Structure</div>
                        <div style="display:flex;flex-direction:column;gap:0.4rem;margin-top:0.5rem">
                            <div style="font-size:0.7rem;color:#60a5fa;font-weight:600">TOP STORY</div>
                            <div style="font-size:0.7rem;color:rgba(255,255,255,0.3)">IN-DEPTH ANALYSIS</div>
                            <div style="font-size:0.7rem;color:rgba(255,255,255,0.3)">BRIEFING</div>
                            <div style="font-size:0.7rem;color:rgba(255,255,255,0.3)">EXPERT COMMENTARY</div>
                            <div style="font-size:0.7rem;color:rgba(255,255,255,0.3)">MARKET IMPACT</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════
# STATISTICS
# ════════════════════════════════════════════
st.markdown("""
<section class="section stats-section">
    <div class="section-inner">
        <div style="text-align:center;margin-bottom:3rem">
            <div class="section-label">
                <span class="section-label-dot"></span>
                Intelligence Metrics
            </div>
        </div>
        <div class="stats-grid">
            <div class="glass stat-card">
                <div class="stat-value">70B</div>
                <div class="stat-label">Model Parameters</div>
            </div>
            <div class="glass stat-card">
                <div class="stat-value">2K+</div>
                <div class="stat-label">Words Per Edition</div>
            </div>
            <div class="glass stat-card">
                <div class="stat-value">8</div>
                <div class="stat-label">Newspaper Sections</div>
            </div>
            <div class="glass stat-card">
                <div class="stat-value">∞</div>
                <div class="stat-label">Topics Explorable</div>
            </div>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════
# HOW IT WORKS
# ════════════════════════════════════════════
st.markdown("""
<section class="section how-section">
    <div class="section-inner">
        <div class="how-header">
            <div class="section-label">
                <span class="section-label-dot"></span>
                Workflow
            </div>
            <h2 class="how-title">From Topic to Publication</h2>
            <p class="how-sub">Four seamless steps from idea to a complete newspaper edition.</p>
        </div>
        <div class="how-steps">
            <div class="glass how-step">
                <div class="how-step-num">01</div>
                <div class="how-step-title">Research</div>
                <div class="how-step-desc">Firecrawl searches the web for the most relevant and current sources on your topic.</div>
            </div>
            <div class="glass how-step">
                <div class="how-step-num">02</div>
                <div class="how-step-title">Analyze</div>
                <div class="how-step-desc">The AI evaluates findings, identifies key themes, and structures the narrative.</div>
            </div>
            <div class="glass how-step">
                <div class="how-step-num">03</div>
                <div class="how-step-title">Compose</div>
                <div class="how-step-desc">A 70B-parameter model writes a full newspaper with premium editorial quality.</div>
            </div>
            <div class="glass how-step">
                <div class="how-step-num">04</div>
                <div class="how-step-title">Publish</div>
                <div class="how-step-desc">Download your edition in markdown format — ready to share, print, or publish.</div>
            </div>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════
# TOOL / GENERATOR
# ════════════════════════════════════════════
st.markdown("""
<section class="section tool-section" id="generator">
    <div class="section-inner">
        <div class="tool-header">
            <div class="section-label">
                <span class="section-label-dot"></span>
                Create Edition
            </div>
            <h2 class="tool-title">Generate Your Newspaper</h2>
            <p class="tool-sub">Enter a topic and our AI will research, analyze, and compose a premium edition.</p>
        </div>
""", unsafe_allow_html=True)

left_col, right_col = st.columns([1, 1.4], gap="large")

with left_col:
    search_limit = st.number_input("Sources", min_value=1, max_value=10, value=5)
    time_range = st.selectbox(
        "Time range",
        options=[
            ("Past hour", "qdr:h"), ("Past 24h", "qdr:d"),
            ("Past week", "qdr:w"), ("Past month", "qdr:m"),
            ("Past year", "qdr:y")
        ],
        format_func=lambda x: x[0], index=2
    )

    st.markdown('<div class="glass command-card">', unsafe_allow_html=True)
    topic = st.text_input(
        "Topic",
        value=st.session_state.get("topic", ""),
        placeholder='Enter any topic — e.g. "Latest AI breakthroughs"',
        key="topic_input",
        label_visibility="collapsed"
    )
    generate_clicked = st.button("Generate Edition", type="primary", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass command-card">', unsafe_allow_html=True)
    st.markdown('<div class="quick-label">Try These Topics</div>', unsafe_allow_html=True)
    example_topics = [
        "What happened in AI this week?",
        "Latest AI model releases compared",
        "AI in healthcare breakthroughs",
        "Future of autonomous vehicles",
    ]
    cols = st.columns(2)
    for i, topic_ex in enumerate(example_topics):
        with cols[i % 2]:
            if st.button(topic_ex, key=f"ex_{topic_ex}", use_container_width=True, type="secondary"):
                st.session_state.topic = topic_ex
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with right_col:
    response = None
    if generate_clicked:
        response = generate_newsletter()

    st.markdown('<div class="glass output-card">', unsafe_allow_html=True)
    st.markdown('<div class="output-header">', unsafe_allow_html=True)
    st.markdown('<h3>Edition Output</h3><span style="font-size:0.65rem;color:rgba(255,255,255,0.2)">Markdown</span>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="output-body">', unsafe_allow_html=True)

    if response and hasattr(response, 'content'):
        st.markdown(response.content)
        url_safe_topic = topic.lower().replace(" ", "-")
        st.download_button(
            label="Download Edition",
            data=response.content,
            file_name=f"the-global-ai-daily-{url_safe_topic}.md",
            mime="text/markdown",
            use_container_width=True
        )
    else:
        st.markdown(
            '<p style="color:rgba(255,255,255,0.55);">Start by entering a topic and clicking Generate Edition. Your AI newspaper will appear here.</p>',
            unsafe_allow_html=True
        )

    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ── API Keys Sidebar ──
with st.sidebar:
    st.markdown("### API Keys")
    firecrawl_api_key = st.text_input(
        "Firecrawl", value=os.getenv("FIRECRAWL_API_KEY", ""),
        type="password", placeholder="fc-...",
        help="Get your API key from https://firecrawl.dev"
    )
    nebius_api_key = st.text_input(
        "Nebius AI", value=os.getenv("NEBIUS_API_KEY", ""),
        type="password", placeholder="v1...",
        help="Your Nebius API key"
    )
    if firecrawl_api_key:
        os.environ["FIRECRAWL_API_KEY"] = firecrawl_api_key
    if nebius_api_key:
        os.environ["NEBIUS_API_KEY"] = nebius_api_key

    st.markdown("---")
    st.markdown("### Ecosystem")
    st.markdown(
        "<div style='color:rgba(255,255,255,0.35);font-size:0.78rem;line-height:1.7'>"
        "Powered by <strong style='color:rgba(255,255,255,0.5)'>Agno</strong> · "
        "<strong style='color:rgba(255,255,255,0.5)'>Nebius AI</strong> · "
        "<strong style='color:rgba(255,255,255,0.5)'>Firecrawl</strong>"
        "</div>",
        unsafe_allow_html=True
    )

# ── Generate ──
def generate_newsletter():
    if not topic:
        st.error("Please enter a topic.")
        return None
    if not firecrawl_api_key or not nebius_api_key:
        st.error("Please provide both API keys in the sidebar.")
        return None

    with st.spinner("Researching and composing your newspaper edition..."):
        try:
            response = NewsletterGenerator(
                topic=topic,
                search_limit=search_limit,
                time_range=time_range[1]
            )
            return response
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
            return None

# ════════════════════════════════════════════
# TESTIMONIALS
# ════════════════════════════════════════════
st.markdown("""
<section class="section testimonials-section">
    <div class="section-inner">
        <div style="text-align:center;margin-bottom:3rem">
            <div class="section-label">
                <span class="section-label-dot"></span>
                Testimonials
            </div>
            <h2 class="how-title">Trusted by the<br>Intelligence Community</h2>
        </div>
        <div class="testimonials-grid">
            <div class="glass testimonial-card">
                <div class="testimonial-quote">"The quality of the editorial output is remarkable. It reads like a seasoned journalist wrote it."</div>
                <div class="testimonial-author">
                    <div class="testimonial-avatar">AS</div>
                    <div>
                        <div class="testimonial-name">Dr. Alex Sun</div>
                        <div class="testimonial-role">AI Research Lead</div>
                    </div>
                </div>
            </div>
            <div class="glass testimonial-card">
                <div class="testimonial-quote">"Having a 70B model generate full newspaper editions on any topic is genuinely useful."</div>
                <div class="testimonial-author">
                    <div class="testimonial-avatar">MK</div>
                    <div>
                        <div class="testimonial-name">Maria Kovacs</div>
                        <div class="testimonial-role">Product Manager</div>
                    </div>
                </div>
            </div>
            <div class="glass testimonial-card">
                <div class="testimonial-quote">"The research capability combined with editorial structure makes this stand out."</div>
                <div class="testimonial-author">
                    <div class="testimonial-avatar">JR</div>
                    <div>
                        <div class="testimonial-name">James Ren</div>
                        <div class="testimonial-role">Tech Journalist</div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════
# CTA
# ════════════════════════════════════════════
st.markdown("""
<section class="section cta-section">
    <div class="section-inner">
        <div class="cta-content">
            <h2 class="cta-title">
                The Future of<br>
                News is <em>Generated</em>
            </h2>
            <p class="cta-sub">
                Enter any topic above and experience AI-powered journalism at its finest.
            </p>
            <a href="#generator" class="cta-btn">
                Start Your First Edition
                <span style="font-size:1.2rem">→</span>
            </a>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════
# FOOTER
# ════════════════════════════════════════════
st.markdown("""
<footer class="section footer-section">
    <div class="section-inner">
        <div class="footer-inner">
            <div class="footer-brand">◆ The Global AI Daily</div>
            <div class="footer-links">
                <span class="footer-link">Agno</span>
                <span class="footer-link">Nebius AI</span>
                <span class="footer-link">Firecrawl</span>
                <span class="footer-link">Documentation</span>
            </div>
        </div>
    </div>
</footer>
</div>
""", unsafe_allow_html=True)
