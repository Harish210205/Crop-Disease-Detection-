{% extends "base.html" %}
{% block title %}Analysis History{% endblock %}
{% block content %}
<div class="page-wrap">
  <div class="container">
    <div class="page-topbar">
      <div>
        <div class="page-tag"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>Analysis History</div>
        <h1 class="page-title">Your Diagnostic History</h1>
        <p class="page-sub">All plant analyses you've submitted, with full diagnostic reports.</p>
      </div>
      <div class="page-topbar-right">
        <a href="{{ url_for('predict') }}" class="btn btn-primary btn-sm">
          <svg viewBox="0 0 24 24"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
          New Analysis
        </a>
      </div>
    </div>

    {% if preds.items %}
    <div class="history-cards-grid">
      {% for pred in preds.items %}
      <a href="{{ url_for('prediction_detail', pid=pred.id) }}" class="hist-card">
        <div class="hist-card-img">
          <img src="{{ url_for('uploaded_file', filename=pred.image_filename) }}" alt="" loading="lazy">
          <span class="hist-badge {{ 'badge-healthy' if pred.is_healthy else 'badge-disease' }}">
            {% if pred.is_healthy %}✓{% else %}⚠{% endif %}
          </span>
        </div>
        <div class="hist-card-body">
          <div class="hist-card-name">{{ pred.display_name }}</div>
          <div class="hist-card-crop">{{ pred.crop }}</div>
          <div class="hist-card-meta">
            <span class="hist-conf {{ pred.severity_class }}">{{ pred.confidence_display }}</span>
            <span class="hist-date">{{ pred.created_display }}</span>
          </div>
          {% if pred.severity %}
          <div class="hist-sev hist-sev-{{ pred.severity_class }}">{{ pred.severity }} severity</div>
          {% endif %}
        </div>
      </a>
      {% endfor %}
    </div>

    <!-- Pagination -->
    {% if preds.pages > 1 %}
    <div class="pagination">
      {% if preds.has_prev %}
      <a href="{{ url_for('history', page=preds.prev_num) }}" class="btn btn-ghost btn-sm">← Previous</a>
      {% endif %}
      <span class="page-info">Page {{ preds.page }} of {{ preds.pages }}</span>
      {% if preds.has_next %}
      <a href="{{ url_for('history', page=preds.next_num) }}" class="btn btn-ghost btn-sm">Next →</a>
      {% endif %}
    </div>
    {% endif %}

    {% else %}
    <div class="empty-page-state">
      <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
      <h3>No analyses yet</h3>
      <p>Upload your first leaf image to start building your diagnostic history.</p>
      <a href="{{ url_for('predict') }}" class="btn btn-primary">Start Analyzing</a>
    </div>
    {% endif %}
  </div>
</div>
{% endblock %}
