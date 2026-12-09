-- selecting database
SELECT current_database();

-- CREATE TABLES
-- 1. patients

CREATE TABLE patients(
patient_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
name VARCHAR(100) NOT NULL,
phone VARCHAR(15) UNIQUE NOT NULL,
email VARCHAR(150) UNIQUE NOT NULL,
age INTEGER CHECK (age > 0 and age <= 120) ,
gender VARCHAR(20),
blood_group VARCHAR(5),
address TEXT,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. doctors
CREATE TABLE doctors(
doctor_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
name VARCHAR(100) NOT NULL,
phone VARCHAR(15) UNIQUE NOT NULL,
email VARCHAR(150) UNIQUE NOT NULL,
specialization VARCHAR(100) NOT NULL,
qualification VARCHAR(100),
consultation_fee NUMERIC(10, 2)
	CHECK (consulation_fee >= 0) DEFAULT 0,
experience INTEGER CHECK(experience >= 0) DEFAULT 0,
in_time TIME,
out_time TIME,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	CHECK(
		in_time IS NULL OR out_time IS NULL
		OR out_time > in_time
);

-- 3. slots

CREATE TABLE slots(
slot_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
doctor_id BIGINT NOT NULL,
slot_date DATE NOT NULL,
start_time TIME NOT NULL,
end_time TIME NOT NULL,
is_booked BOOLEAN DEFAULT FALSE,

CONSTRAINT fk_slot_doctor
	FOREIGN KEY (doctor_id)
	REFERENCES doctors(doctor_id)
	ON DELETE CASCADE,

CONSTRAINT unique_doctor_slot
	UNIQUE (doctor_id, slot_date, start_time),

CHECK (end_time > start_time)
);

-- 4. appointments
CREATE TABLE appointments(
appointment_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
patient_id BIGINT NOT NULL,
doctor_id BIGINT NOT NULL,
slot_id BIGINT NOT NULL,
status VARCHAR(20) DEFAULT "BOOKED",
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

CONSTRAINT fk_appointment_patient
	FOREIGN KEY (patient_id)
	REFERENCES patients(patient_id),

CONSTRAINT fk_appointment_doctor
	FOREIGN KEY (doctor_id)
	REFERENCES doctors(doctor_id),

CONSTRAINT fk_appointment_slot
	FOREIGN KEY (slot_id)
	REFERENCES slots(slot_id),

CHECK (
	status IN ("BOOKED", "COMPLETED", "CANCELLED")
);

-- INDEXES FOR COMMON SEARCHES
CREATE INDEX idx_patient_name
ON patients(name);

CREATE INDEX idx_doctor_specialization
ON doctors(specialization);

CREATE INDEX idx_slot_date
ON slots(slot_date);

CREATE INDEX idx_appointment_patient
ON appointments(patient_id);
