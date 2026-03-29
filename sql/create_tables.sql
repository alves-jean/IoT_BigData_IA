-- ============================================
-- RESET COMPLETO (AMBIENTE LIMPO)
-- ============================================

DROP TABLE IF EXISTS temperature_readings CASCADE;
DROP TABLE IF EXISTS devices CASCADE;

-- ============================================
-- TABELA DE DISPOSITIVOS
-- ============================================

CREATE TABLE devices (
    device_id VARCHAR(255) PRIMARY KEY,
    location VARCHAR(100),
    description TEXT
);

COMMENT ON TABLE devices IS 'Tabela de cadastro de dispositivos IoT';

-- ============================================
-- TABELA DE LEITURAS
-- ============================================

CREATE TABLE temperature_readings (
    id SERIAL PRIMARY KEY,
    device_id VARCHAR(255) NOT NULL,
    temperature NUMERIC(5,2) NOT NULL,
    timestamp TIMESTAMP NOT NULL,

    -- Constraint de temperatura válida
    CONSTRAINT chk_temperature_range
    CHECK (temperature BETWEEN -50 AND 150),

    -- Foreign Key correta (criada junto)
    CONSTRAINT fk_device
    FOREIGN KEY (device_id)
    REFERENCES devices(device_id)
    ON DELETE CASCADE
);

COMMENT ON TABLE temperature_readings IS 'Tabela de leituras de temperatura de dispositivos IoT';

COMMENT ON COLUMN temperature_readings.device_id IS 'Identificador do dispositivo IoT';
COMMENT ON COLUMN temperature_readings.temperature IS 'Temperatura registrada pelo sensor';
COMMENT ON COLUMN temperature_readings.timestamp IS 'Data e hora da leitura';

-- ============================================
-- ÍNDICES (PERFORMANCE)
-- ============================================

CREATE INDEX idx_device_id
ON temperature_readings (device_id);

CREATE INDEX idx_timestamp
ON temperature_readings (timestamp);

CREATE INDEX idx_device_time
ON temperature_readings (device_id, timestamp);

-- ============================================
-- DADOS DE EXEMPLO (OPCIONAL)
-- ============================================

INSERT INTO devices (device_id, location, description)
VALUES 
('device_1', 'Sala', 'Sensor de temperatura da sala'),
('device_2', 'Cozinha', 'Sensor de temperatura da cozinha')
ON CONFLICT (device_id) DO NOTHING;

-- ============================================
-- VERIFICAÇÃO
-- ============================================

SELECT * FROM temperature_readings LIMIT 500;