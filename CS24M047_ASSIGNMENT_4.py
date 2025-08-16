from owlready2 import *
import xml.etree.ElementTree as ET
from rdflib import Graph, URIRef, Literal, Namespace, RDF
from owlrl import DeductiveClosure, RDFS_Semantics

# Load the OWL ontology
ontology_path = "HealthcareManagement.owx"  # Updated with actual path
onto = get_ontology(ontology_path).load()

# Namespace for RDF triples
EX = Namespace("http://example.org/ontology#")

# Parse XML data and convert to RDF triples
xml_path = "a2.xml"  # Updated with actual path
root = ET.parse(xml_path).getroot()

with onto:
    graph = Graph()
    graph.bind("ex", EX)

    # Conversion logic for XML structure
    for doctor in root.findall(".//Doctor"):
        name = doctor.find("name").text
        specialty = doctor.find("specializedIn").text
        works_at = doctor.find("worksAt").text

        # Create RDF triples for doctors
        subject = URIRef(EX[name.replace(' ', '_')])
        graph.add((subject, RDF.type, EX.Doctor))
        graph.add((subject, EX.specializedIn, Literal(specialty)))
        graph.add((subject, EX.worksAt, Literal(works_at)))

    for patient in root.findall(".//Patient"):
        patient_name = patient.find("name").text
        patient_subject = URIRef(EX[patient_name.replace(' ', '_')])
        graph.add((patient_subject, RDF.type, EX.Patient))

        for appointment in patient.findall(".//Appointment"):
            doctor = appointment.find("doctor").text.replace(' ', '_')
            date = appointment.find("date").text
            time = appointment.find("time").text
            results_in = appointment.find("resultsIn").text

            # Create RDF triples for appointments
            appointment_subject = URIRef(EX[f"{patient_name.replace(' ', '_')}_Appointment_{date}"])
            graph.add((appointment_subject, EX.hasDoctor, URIRef(EX[doctor])))
            graph.add((appointment_subject, EX.appointmentDate, Literal(date)))
            graph.add((appointment_subject, EX.appointmentTime, Literal(time)))
            graph.add((appointment_subject, EX.resultsIn, Literal(results_in)))
            graph.add((patient_subject, EX.hasAppointment, appointment_subject))

    def infer_triples(g):
        DeductiveClosure(RDFS_Semantics).expand(g)
        return g

    # Save RDF triples to a file
    graph.serialize(destination="output_triples.rdf", format="turtle")

    # Load RDF triples into the ontology
    graph_owlready = default_world.as_rdflib_graph()
    for triple in graph:
        graph_owlready.add(triple)

    # Run reasoner
    #sync_reasoner_hermit(infer_property_values=True)

    # Print inferred triples
    for s, p, o in graph_owlready:
        print(f"{s} {p} {o}")

    # Save inferred triples if needed
    graph_owlready.serialize(destination="inferred_triples.rdf", format="turtle")
