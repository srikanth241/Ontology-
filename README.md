README - Healthcare Management Ontology Inference Program

Overview
This project is part of Assignment 4 for the Theory and Applications of Ontologies (CS6852) course. The program integrates XML data from a healthcare management system with an OWL ontology, then performs reasoning to infer additional relationships. The goal is to map XML data into RDF triples, check for consistency, and infer new triples using an OWL reasoner.

File Structure
- HealthcareManagement.owx : The OWL ontology file created in Assignment 3, which models the healthcare domain 
- CS24M047_DATA.xml: The XML file representing data from the healthcare system, including information on patients, doctors, appointments, treatments, etc.
- CS24M047_ASSIGNMENT_4.py: The Python program that extracts data from `data.xml`, maps it to RDF triples, and combines it with `ontology.owl` for reasoning.
- output_triples.rdf: The file where all extracted RDF triples are saved in Turtle format.
- inferred_triples.rdf: The file where all inferred RDF triples are saved in Turtle format.
- ONTOLOGY.readme: This file, explaining the setup, usage, and functionality of the program.

Requirements
- Python 3.x
- OWLReady2: A Python library for working with OWL ontologies.
- RDFlib: A library for handling RDF data in Python.
- Java (if using a reasoner that requires it): For external reasoners like Pellet or HermiT.

Install the required libraries using:
```bash
pip install owlready2 rdflib
```

Setup Instructions
1. Ensure all files are in the same directory for ease of access, or modify file paths in `mapping_program.py` as needed.
2. Load the ontology and XML data in the program to generate RDF triples consistent with the ontology.

Running the Program
1. Run the program with the following command:
   ```bash
   python mapping_program.py
   ```
2. The program will:
   - Parse `CS24M047_DATA.xml` to extract healthcare data (e.g., patients, doctors, and appointments).
   - Map extracted data to RDF triples that align with the classes and properties in `HealthcareManagement.owl`.
   - Integrate these triples with the ontology and perform a consistency check.
   - Run a reasoner to infer additional relationships and output both original and inferred triples.

3. Output: The existing RDF triples are saved in `output_triples.rdf`.
	The extracted RDF triples are saved in `inferred_triples.rdf`.

Program Workflow
1. XML to RDF Mapping: Parses `CS24M047_DATA.xml` and maps entities (e.g., `Patient`, `Doctor`) and relationships (e.g., `hasAppointment`, `prescribes`) to RDF triples.
2. Ontology Integration : Loads `HealthcareManagement.owl` and combines it with the RDF triples.
3. Reasoning : Runs an OWL reasoner (HermiT or Pellet) to infer additional triples. For example, it might infer that a patient diagnosed with `Diabetes` should have a record of `MedicalRecord` in the hospital.
4. Output Generation: Saves both extracted and inferred triples.