CREATE TABLE IF NOT EXISTS experiments (
    experiment_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    created_at TEXT NOT NULL,
    model_identifier TEXT NOT NULL,
    model_version TEXT NOT NULL,
    status TEXT NOT NULL,
    manifest_path TEXT NOT NULL,
    results_path TEXT NOT NULL,
    source_ids_json TEXT NOT NULL,
    parameters_json TEXT NOT NULL,
    solver_config_json TEXT NOT NULL,
    warnings_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS experiment_parameters (
    experiment_id TEXT NOT NULL,
    parameter_name TEXT NOT NULL,
    value_json TEXT NOT NULL,
    units TEXT NOT NULL,
    source TEXT NOT NULL,
    PRIMARY KEY (experiment_id, parameter_name),
    FOREIGN KEY (experiment_id) REFERENCES experiments(experiment_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS simulation_results (
    experiment_id TEXT PRIMARY KEY,
    csv_path TEXT NOT NULL,
    npz_path TEXT NOT NULL,
    checksum_path TEXT NOT NULL,
    FOREIGN KEY (experiment_id) REFERENCES experiments(experiment_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS validation_results (
    experiment_id TEXT PRIMARY KEY,
    status TEXT NOT NULL,
    checks_json TEXT NOT NULL,
    FOREIGN KEY (experiment_id) REFERENCES experiments(experiment_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS scientific_sources (
    source_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    authors TEXT NOT NULL,
    publication_year INTEGER,
    doi_or_url TEXT NOT NULL,
    venue TEXT NOT NULL,
    peer_review_status TEXT NOT NULL,
    relevant_equations TEXT NOT NULL,
    implementation_references TEXT NOT NULL,
    limitations TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS model_versions (
    model_identifier TEXT NOT NULL,
    model_version TEXT NOT NULL,
    provenance TEXT NOT NULL,
    limitations TEXT NOT NULL,
    PRIMARY KEY (model_identifier, model_version)
);

CREATE TABLE IF NOT EXISTS solver_configurations (
    experiment_id TEXT PRIMARY KEY,
    method TEXT NOT NULL,
    rtol REAL NOT NULL,
    atol REAL NOT NULL,
    max_step REAL NOT NULL,
    first_step REAL,
    FOREIGN KEY (experiment_id) REFERENCES experiments(experiment_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS experiment_events (
    experiment_id TEXT NOT NULL,
    event_name TEXT NOT NULL,
    event_time REAL NOT NULL,
    FOREIGN KEY (experiment_id) REFERENCES experiments(experiment_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_experiments_created_at ON experiments(created_at);
CREATE INDEX IF NOT EXISTS idx_sources_title ON scientific_sources(title);
