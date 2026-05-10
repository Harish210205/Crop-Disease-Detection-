{% extends "base.html" %}
{% block title %}Home{% endblock %}

{% block content %}

<!-- ════ HERO ════ -->
<section class="hero">
  <div class="hero-bg">
    <svg viewBox="0 0 1200 800" preserveAspectRatio="xMidYMid slice">
      <defs>
        <pattern id="hexPat" x="0" y="0" width="80" height="92.4" patternUnits="userSpaceOnUse">
          <polygon points="40,5 75,24 75,62 40,81 5,62 5,24" fill="none" stroke="rgba(74,140,98,0.12)" stroke-width="1"/>
        </pattern>
      </defs>
      <rect width="100%" height="100%" fill="url(#hexPat)"/>
    </svg>
  </div>

  <div class="hero-content">
    <div class="hero-eyebrow">
      <svg viewBox="0 0 24 24" class="eyebrow-icon"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg>
      PLANT PATHOLOGY INTELLIGENCE · MobileNetV2 · 95.8% ACCURACY
    </div>

    <h1 class="hero-title">
      Detect. Diagnose.<br>
      <em class="hero-accent">Heal Your Crops.</em>
    </h1>

    <p class="hero-subtitle">
      Upload a photograph of any plant leaf. Our deep learning model — trained on 54,000+ annotated specimens across 38 disease classes — delivers accurate diagnosis, severity assessment, and evidence-based treatment guidance in under 2 seconds.
    </p>

    <div class="hero-actions">
      <a href="{{ url_for('predict') }}" class="btn btn-primary btn-xl">
        <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
        Analyze a Specimen
      </a>
      <a href="{{ url_for('about') }}" class="btn btn-outline btn-xl">
        <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
        How It Works
      </a>
    </div>

    <div class="kpi-strip">
      <div class="kpi">
        <svg viewBox="0 0 24 24" class="kpi-icon"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/></svg>
        <span class="kpi-val">54,305</span>
        <span class="kpi-lbl">Training Images</span>
      </div>
      <div class="kpi-divider"></div>
      <div class="kpi">
        <svg viewBox="0 0 24 24" class="kpi-icon"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/></svg>
        <span class="kpi-val">38</span>
        <span class="kpi-lbl">Disease Classes</span>
      </div>
      <div class="kpi-divider"></div>
      <div class="kpi">
        <svg viewBox="0 0 24 24" class="kpi-icon"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
        <span class="kpi-val">95.8%</span>
        <span class="kpi-lbl">Test Accuracy</span>
      </div>
      <div class="kpi-divider"></div>
      <div class="kpi">
        <svg viewBox="0 0 24 24" class="kpi-icon"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
        <span class="kpi-val">&lt;2s</span>
        <span class="kpi-lbl">Inference Time</span>
      </div>
      {% if stats.total_predictions > 0 %}
      <div class="kpi-divider"></div>
      <div class="kpi">
        <svg viewBox="0 0 24 24" class="kpi-icon"><path d="M22 11.08V12a10 10 0 11-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
        <span class="kpi-val">{{ stats.total_predictions }}</span>
        <span class="kpi-lbl">Analyses Run</span>
      </div>
      {% endif %}
    </div>
  </div>
</section>

<!-- ════ HOW IT WORKS ════ -->
<section class="section section-alt">
  <div class="container">
    <div class="section-header">
      <div class="section-tag">Platform Workflow</div>
      <h2 class="section-title">How LeafSense Works</h2>
      <p class="section-sub">Three simple steps from field observation to actionable diagnosis.</p>
    </div>

    <div class="steps-grid">
      <div class="step-card">
        <div class="step-num">01</div>
        <div class="step-icon-wrap" style="background:rgba(45,90,61,0.3);border-color:rgba(74,140,98,0.3)">
          <svg viewBox="0 0 24 24"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
        </div>
        <h3>Upload Leaf Image</h3>
        <p>Photograph a plant leaf showing potential symptoms. Drag and drop or browse to upload. Supports JPG, PNG, WebP up to 16 MB. Best results: clear focus, natural daylight, single leaf on neutral background.</p>
      </div>
      <div class="step-card">
        <div class="step-num">02</div>
        <div class="step-icon-wrap" style="background:rgba(140,100,20,0.3);border-color:rgba(212,168,67,0.3)">
          <svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="3" y1="15" x2="21" y2="15"/><line x1="9" y1="3" x2="9" y2="21"/><line x1="15" y1="3" x2="15" y2="21"/></svg>
        </div>
        <h3>AI CNN Analysis</h3>
        <p>Our MobileNetV2 model, fine-tuned via transfer learning on PlantVillage, preprocesses the image to 224×224 pixels, runs convolutional feature extraction, and produces a probability distribution across 38 disease classes.</p>
      </div>
      <div class="step-card">
        <div class="step-num">03</div>
        <div class="step-icon-wrap" style="background:rgba(20,60,140,0.3);border-color:rgba(67,120,212,0.3)">
          <svg viewBox="0 0 24 24"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2h11"/></svg>
        </div>
        <h3>Receive Full Report</h3>
        <p>Get a complete diagnostic report: disease identification, confidence score, pathogen classification, severity level, seasonal context, symptom description, treatment protocols, and prevention strategies.</p>
      </div>
    </div>
  </div>
</section>

<!-- ════ PLATFORM FEATURES ════ -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <div class="section-tag">Capabilities</div>
      <h2 class="section-title">Everything You Need for<br>Precision Crop Health Management</h2>
    </div>
    <div class="features-grid">
      <div class="feat-card">
        <div class="feat-icon-wrap">
          <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
        </div>
        <h3>38-Class Deep Diagnosis</h3>
        <p>Identifies diseases across tomato, potato, corn, grape, apple, pepper, strawberry, peach, cherry, squash, raspberry, and blueberry — both diseased and healthy states.</p>
        <div class="feat-tag">Deep Learning</div>
      </div>
      <div class="feat-card">
        <div class="feat-icon-wrap">
          <svg viewBox="0 0 24 24"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
        </div>
        <h3>Confidence Scoring</h3>
        <p>Each prediction includes a calibrated confidence percentage, severity index (None / Moderate / High), and economic loss estimate to help prioritize treatment urgency and resource allocation.</p>
        <div class="feat-tag">Quantified Trust</div>
      </div>
      <div class="feat-card">
        <div class="feat-icon-wrap">
          <svg viewBox="0 0 24 24"><path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0016.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 002 8.5c0 2.3 1.5 4.05 3 5.5l7 7 7-7z"/></svg>
        </div>
        <h3>Treatment Protocols</h3>
        <p>Agronomist-validated treatment plans for each disease including specific fungicide recommendations, dosages, application timing, organic alternatives, and post-treatment monitoring guidance.</p>
        <div class="feat-tag">Actionable</div>
      </div>
      <div class="feat-card">
        <div class="feat-icon-wrap">
          <svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
        </div>
        <h3>Internet Identity Auth</h3>
        <p>Sign in with Dfinity's Internet Identity for blockchain-based authentication — no passwords, no tracking. Alternatively use standard email/password with PBKDF2-SHA256 hashed credentials.</p>
        <div class="feat-tag">Secure</div>
      </div>
      <div class="feat-card">
        <div class="feat-icon-wrap">
          <svg viewBox="0 0 24 24"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/></svg>
        </div>
        <h3>Persistent History</h3>
        <p>All predictions stored in SQLite with full metadata. Review your diagnostic history, track disease patterns across seasons, export reports as PDF, and annotate findings with field notes.</p>
        <div class="feat-tag">SQLite Storage</div>
      </div>
      <div class="feat-card">
        <div class="feat-icon-wrap">
          <svg viewBox="0 0 24 24"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
        </div>
        <h3>Research Analytics</h3>
        <p>Full model performance benchmarks — accuracy, precision, recall, F1-score, training curves — plus real-time disease prevalence statistics aggregated from all platform analyses.</p>
        <div class="feat-tag">Research Grade</div>
      </div>
    </div>
  </div>
</section>

<!-- ════ SUPPORTED CROPS ════ -->
<section class="section section-alt">
  <div class="container">
    <div class="section-header">
      <div class="section-tag">Supported Species</div>
      <h2 class="section-title">14 Crop Species · 38 Disease Classes</h2>
      <p class="section-sub">All classes sourced from the open-access PlantVillage dataset (Hughes & Salathé, 2015).</p>
    </div>
    <div class="crop-grid">
      {% set crops = [
        ("🍅","Tomato","9 classes"),("🥔","Potato","3 classes"),("🌽","Corn","4 classes"),
        ("🍇","Grape","4 classes"),("🍎","Apple","4 classes"),("🌶️","Bell Pepper","2 classes"),
        ("🍓","Strawberry","2 classes"),("🍑","Peach","2 classes"),("🍒","Cherry","2 classes"),
        ("🫐","Blueberry","1 class"),("🫐","Raspberry","1 class"),("🎃","Squash","1 class"),
        ("🌻","Soybean","1 class"),("🌿","General","2 classes")
      ] %}
      {% for icon, name, classes in crops %}
      <div class="crop-tile">
        <span class="crop-emoji">{{ icon }}</span>
        <span class="crop-name">{{ name }}</span>
        <span class="crop-classes">{{ classes }}</span>
      </div>
      {% endfor %}
    </div>
  </div>
</section>

<!-- ════ RECENT ANALYSES ════ -->
{% if recent %}
<section class="section">
  <div class="container">
    <div class="section-header">
      <div class="section-tag">Live Activity</div>
      <h2 class="section-title">Recent Analyses</h2>
    </div>
    <div class="recent-grid">
      {% for pred in recent %}
      <a href="{{ url_for('prediction_detail', pid=pred.id) }}" class="recent-card {{ 'healthy' if pred.is_healthy else 'diseased' }}">
        <div class="recent-card-img">
          <img src="{{ url_for('uploaded_file', filename=pred.image_filename) }}" alt="Leaf" loading="lazy">
          <div class="recent-badge {{ 'badge-healthy' if pred.is_healthy else 'badge-disease' }}">
            {% if pred.is_healthy %}✓ Healthy{% else %}⚠ Disease{% endif %}
          </div>
        </div>
        <div class="recent-card-body">
          <div class="recent-card-title">{{ pred.display_name }}</div>
          <div class="recent-card-meta">
            <span>{{ pred.crop }}</span>
            <span class="conf-pill">{{ pred.confidence_display }}</span>
          </div>
          <div class="recent-card-time">{{ pred.created_display }}</div>
        </div>
      </a>
      {% endfor %}
    </div>
  </div>
</section>
{% endif %}

<!-- ════ CTA ════ -->
<section class="cta-section">
  <div class="container">
    <div class="cta-box">
      <div class="cta-left">
        <h2>Start Diagnosing Your Crops Today</h2>
        <p>No subscription required. Upload a leaf photo and receive a complete diagnostic report in under 2 seconds. Sign up to save your analysis history and track disease patterns over time.</p>
        <div class="cta-actions">
          <a href="{{ url_for('predict') }}" class="btn btn-amber btn-xl">
            <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
            Try Free Diagnosis
          </a>
          {% if not current_user %}
          <a href="{{ url_for('signup') }}" class="btn btn-outline btn-xl">Create Free Account</a>
          {% endif %}
        </div>
      </div>
      <div class="cta-right">
        <div class="cta-stat-grid">
          <div class="cta-stat">
            <span class="cta-stat-val">{{ stats.total_predictions or '0' }}</span>
            <span class="cta-stat-lbl">Analyses Completed</span>
          </div>
          <div class="cta-stat">
            <span class="cta-stat-val">{{ stats.diseases_detected or '0' }}</span>
            <span class="cta-stat-lbl">Diseases Detected</span>
          </div>
          <div class="cta-stat">
            <span class="cta-stat-val">{{ stats.registered_users or '0' }}</span>
            <span class="cta-stat-lbl">Registered Users</span>
          </div>
          <div class="cta-stat">
            <span class="cta-stat-val">Free</span>
            <span class="cta-stat-lbl">Always</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

{% endblock %}
