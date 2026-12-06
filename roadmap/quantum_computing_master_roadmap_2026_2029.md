# Quantum Computing Career Transition --- Master Roadmap (2026--2029)

**Document status:** Working baseline agreed in December 2026\
**Actual learning start:** August 2026\
**Strategic horizon:** Approximately three years, through July 2029\
**Current learning position:** Week 16 completed; Week 17 is the next
learning stage\
**Primary repository:** `NGogireddy/pythonlabs`\
**Review cadence:** Monthly progress check-ins; formal quarterly roadmap
reviews

------------------------------------------------------------------------

## 1. Purpose of this document

This document is the authoritative strategic baseline for the user's
three-year transition towards quantum software engineering and hybrid
cloud quantum architecture.

It captures:

-   The career objective and professional context.
-   The rationale for the learning direction.
-   The retrospective findings from the first 16 weeks.
-   The agreed learning principles and working relationship.
-   The three-year capability roadmap and milestones.
-   The intended certification sequence.
-   The project portfolio strategy.
-   The future specialisation and career-transition approach.
-   Assumptions, risks, review criteria and decisions that should remain
    stable unless deliberately revised.

Future weekly and monthly plans should be derived from this document.
They should not silently replace its strategic direction. Changes to the
three-year baseline should be made during a formal review and recorded
in the decision log.

## 2. Career destination

### 2.1 Primary objective

Transition within approximately three years into one or both of these
closely related career directions:

1.  **Quantum Software Engineering** --- developing, testing, evaluating
    and operating quantum software and quantum-classical applications.
2.  **Hybrid Cloud Quantum Architecture** --- designing enterprise
    solutions that integrate quantum computing capabilities with
    classical applications, cloud platforms, data services and business
    processes.

The intended professional positioning is:

> An experienced enterprise and cloud architect with deep software
> engineering and data experience, capable of developing quantum
> software and designing hybrid quantum-classical solutions for
> enterprise problems.

The goal is not to discard the user's existing career experience and
become a beginner programmer. The strategy is to combine existing
enterprise, cloud, data and architecture expertise with credible quantum
computing capability.

### 2.2 Career-transition principle

Quantum computing's commercial maturity, the availability of jobs and
the precise shape of future roles are uncertain. The three-year horizon
is therefore a **career-readiness target**, not a guarantee of a job
transition or a prediction that quantum computing will be broadly
commercially mature by July 2029.

The user should be able to demonstrate technical competence, sound
judgement about when quantum computing is and is not appropriate,
practical projects, recognised credentials and the ability to connect
quantum capabilities to enterprise needs.

## 3. Professional starting point and transferable strengths

The learning plan should account for the user's substantial prior
experience:

-   Approximately 21 years in the IT industry.
-   Began as a support analyst working with mainframe applications.
-   Approximately 15 years of mainframe experience, including COBOL, DB2
    and CICS.
-   Experience with AWS migration and cloud technologies.
-   Approximately 3--4 years of PySpark experience.
-   Experience with Java Spring Boot microservices deployed on ECS.
-   Approximately two years in Solution Architecture, including legacy
    migration.
-   Current UK enterprise architecture experience in supplier ordering
    management, logistics and related systems.

### Transferable strengths to leverage

  -----------------------------------------------------------------------
  Existing experience                 Relevance to the quantum career
                                      direction
  ----------------------------------- -----------------------------------
  Mainframe and enterprise systems    Understanding of mission-critical
                                      workloads, reliability, integration
                                      and operational constraints

  AWS and cloud migration             Cloud platforms, orchestration,
                                      security, service integration and
                                      hybrid architectures

  PySpark and data engineering        Data preparation, distributed
                                      processing, numerical workloads and
                                      classical pre/post-processing

  Java microservices                  API design, service boundaries,
                                      application integration and
                                      production engineering

  Solution Architecture               Requirements, trade-offs,
                                      architecture decisions,
                                      non-functional requirements and
                                      stakeholder communication

  Supplier ordering and logistics     Potential real-world problem
                                      domains for optimisation and
                                      decision-support experiments
  -----------------------------------------------------------------------

The user's differentiator should be the combination of **enterprise
architecture + cloud/data engineering + quantum software knowledge +
domain experience**, rather than competing solely as a generic quantum
programmer.

## 4. Retrospective: what has been learned from the first 16 weeks

The original blueprint proposed a 90-day Python bootstrap. The actual
learning started in August 2026, rather than the July 2026 date written
in the original document. By early December 2026, 16 weeks of learning
had been completed.

The original schedule was not met, but the learning direction remained
aligned. The pace was adjusted to improve conceptual depth and
sustainability.

### 4.1 Actual learning progression

  -----------------------------------------------------------------------
  Learning period                     Main work completed
  ----------------------------------- -----------------------------------
  Weeks 1--4                          Python engineering foundations,
                                      data contracts, testing and
                                      performance-related practices

  Weeks 5--9                          NumPy, numerical computing, linear
                                      algebra, complex numbers and
                                      visualisation

  Weeks 10--13                        Quantum fundamentals, single- and
                                      multi-qubit concepts, gates,
                                      measurement, phase, tensor products
                                      and Bell states

  Week 14                             Qiskit Bell-state preparation, Aer
                                      simulation, measurement counts,
                                      Bell-state decoder and pytest
                                      coverage

  Week 15                             Statevector inspection,
                                      probabilities, phase, density
                                      matrices and Q-sphere visualisation

  Week 16                             Quantum operators, matrix
                                      construction, unitarity, adjoints,
                                      composition, commutators, tensor
                                      products, CNOT and a tested Quantum
                                      Operator Explorer
  -----------------------------------------------------------------------

### 4.2 What is working

The following learning practices have been effective and should be
retained:

1.  **Prediction before execution:** Form a prediction, implement or run
    the circuit, and compare the result.
2.  **Mathematics connected to code:** Use Python and NumPy to make
    mathematical ideas tangible.
3.  **Cumulative projects:** Build projects that combine multiple
    concepts rather than relying on disconnected exercises.
4.  **Engineering discipline:** Use tests, input validation, edge cases,
    numerical checks and readable code.
5.  **Flexible pace:** Do not treat one hour per day as a compulsory
    commitment. Work, family and other responsibilities can affect
    availability.
6.  **Challenge and clarification:** The learner should question
    explanations and request clarification when notation, signs, basis
    ordering or implementation details are unclear.

### 4.3 What needs improvement

The key improvement is not a lack of conceptual understanding. The
learner reports strong understanding of the fundamentals, but wants more
confidence in recalling and applying implementation patterns
independently.

A useful distinction:

  -----------------------------------------------------------------------
  Capability                          Current assessment
  ----------------------------------- -----------------------------------
  Conceptual understanding            Strong foundation; continue
                                      deepening as topics become more
                                      advanced

  Implementation-pattern recall       Developing; API and construction
                                      patterns sometimes need
                                      reinforcement

  Independent implementation          Needs deliberate opportunities and
                                      gradually more challenging
                                      objectives

  Testing and validation              A strength to continue developing

  Integration of multiple concepts    Should become a more frequent
                                      feature of practical work
  -----------------------------------------------------------------------

**Important clarification from the retrospective:** When asked how to
create a Qiskit `Operator` for a scaling matrix, the learner already
knew how to construct the scaling matrix using NumPy. The uncertainty
was specifically how to construct a Qiskit `Operator` from a NumPy
array, since earlier learning had emphasised `Operator.from_label(...)`
and `Operator(qc)`. The relevant pattern is `Operator(numpy_array)`.
This was an API recall/reinforcement issue, not a failure to understand
operators or scaling.

### 4.4 Agreed learning-method adjustment

Use an objective-led approach:

-   State the problem and expected outcome first.
-   Let the learner attempt the task independently.
-   Do not automatically provide hints, scaffolding or a solution.
-   The learner will ask for guidance when needed.
-   Review the implementation, tests and reasoning after the attempt.
-   Reinforce important APIs and implementation patterns at appropriate
    intervals.
-   Do not require memorisation of every API; knowing how to consult
    reliable documentation is part of professional engineering.

The working sequence is:

**Problem → Mathematical model → Implementation → Tests and validation →
Explanation**

This is a learning guide, not a rigid checklist to impose on every small
exercise.

### 4.5 What should not be reinstated

The original plan included a mandatory daily routine of one or two
coding interview problems followed by alternative implementations. This
should not be reinstated as a daily requirement. The objective is
quantum and scientific software engineering, not preparation for general
coding interviews.

Do not repeat every original exercise merely to tick off the original
plan. Revisit topics when they are genuine prerequisites, useful
implementation patterns or identified knowledge gaps.

## 5. Strategic learning principles for the next three years

These principles apply to all future plans.

### 5.1 Conceptual understanding and implementation confidence develop together

Continue to explain the mathematics and quantum concepts, but include
independent implementation opportunities. Do not assume that
understanding an example means the learner can yet reproduce the
implementation pattern without reference.

### 5.2 Learn quantum capabilities before specialising in architecture

Before making hybrid architecture the primary focus, develop a practical
understanding of:

-   What quantum computers can and cannot do.
-   Superposition, entanglement and interference.
-   Quantum measurement and quantum information.
-   Quantum algorithms and their intended problem classes.
-   Potential quantum advantage and the evidence needed to support it.
-   Current hardware constraints, noise and error rates.
-   Classical alternatives and the circumstances in which classical
    computing remains preferable.

Architecture should be informed by real knowledge of the technology, not
by assuming that every enterprise problem benefits from a quantum
component.

### 5.3 Practical evidence matters

Use tested code, project documentation, comparisons with classical
methods, experiment results and clear technical explanations as evidence
of capability.

### 5.4 Certifications validate learning; they do not dictate it

Use relevant, recognised credentials as milestones. Do not allow exam
preparation to displace conceptual understanding or project work.
Schedule examinations only after demonstrating readiness against the
published objectives.

### 5.5 Build domain knowledge progressively

Logistics, supply chain and optimisation are promising areas to
investigate because of the user's enterprise and supplier-ordering
experience. Financial services is another possible domain. Do not commit
to a specialisation until there is enough technical and market evidence.

### 5.6 Keep the plan sustainable

A flexible target of roughly 45--60 minutes when available is
reasonable, but not a daily obligation. There is no backlog penalty for
busy days or breaks. The user controls the pace.

## 6. Three-year roadmap

The roadmap is organised around capabilities and evidence rather than a
rigid calendar. Dates are planning targets and can be adjusted at
quarterly reviews.

### Year 1 --- Quantum foundations and software engineering

**Planning period:** August 2026 -- July 2027\
**Primary outcome:** Become a confident quantum software developer with
strong foundations and independently demonstrated implementation skills.

#### Learning objectives

**Python and numerical engineering** - Consolidate Python skills
relevant to scientific and quantum software. - Use NumPy confidently for
arrays, complex numbers, matrix operations and numerical validation. -
Apply testing, validation, modular design and code-quality practices. -
Strengthen relevant linear algebra, including eigenvalues and
eigenvectors, when needed for quantum observables and measurement.

**Quantum information and fundamentals** - Develop a strong
understanding of states, measurement, superposition, entanglement and
interference. - Understand single- and multi-qubit systems, tensor
products, basis ordering and quantum gates. - Study quantum information
protocols such as teleportation and superdense coding. - Understand Bell
inequalities and CHSH.

**Quantum software** - Use Qiskit to construct circuits, operators and
state representations. - Work with statevectors, simulators, measurement
counts and Qiskit Runtime concepts. - Independently implement selected
quantum information protocols and algorithms. - Build reliable tests and
compare expected mathematical outcomes with simulation results.

**Quantum capabilities and algorithms** - Develop a grounded
understanding of quantum query algorithms. - Study Deutsch-Jozsa,
Grover's search, the Quantum Fourier Transform and the principles behind
Shor's algorithm. - Introduce variational approaches such as VQE and
QAOA at an appropriate level. - Compare quantum algorithms with
classical alternatives and understand the limitations of claims about
advantage.

**Hardware and practical execution** - Understand physical qubits and
the broad characteristics of different hardware technologies. - Study
noise, decoherence, gate errors and measurement errors. - Understand
transpilation, circuit depth, connectivity and backend constraints. -
Gain experience with cloud-accessible quantum hardware when access is
available.

#### Year 1 evidence and deliverables

-   IBM foundational learning credential(s).
-   Preparation for and, when ready, attempt of the IBM Qiskit Developer
    Associate certification.
-   Tested quantum software repositories.
-   At least one quantum information protocol project.
-   At least one quantum algorithm implementation with analysis.
-   A documented simulator-versus-hardware experiment if hardware access
    permits.
-   Clear technical notes explaining concepts, implementation decisions
    and limitations.

#### Year 1 milestone

By July 2027, the learner should be able to explain core quantum
information concepts, independently build and test meaningful Qiskit
programs, implement selected algorithms and interpret simulator/hardware
results with appropriate caution.

### Year 2 --- Advanced quantum computing and practical applications

**Planning period:** August 2027 -- July 2028\
**Primary outcome:** Become capable of developing and evaluating
meaningful quantum applications and understanding the engineering
constraints around them.

#### Learning objectives

**Advanced algorithms** - Study Grover's algorithm, QFT and Shor's
algorithm in greater depth. - Explore VQE, QAOA and variational
algorithms. - Understand quantum optimisation and the problem structures
to which algorithms may apply. - Explore quantum machine learning
selectively, with realistic expectations and classical baselines.

**Evaluation and experimentation** - Compare quantum and classical
approaches using appropriate problem sizes and metrics. - Understand
algorithmic complexity, resource requirements and practical
constraints. - Analyse circuit depth, qubit requirements, noise
sensitivity and execution cost. - Avoid assuming a theoretical speed-up
translates into a practical advantage on current devices.

**Hardware and reliability** - Develop deeper knowledge of hardware
technologies and provider ecosystems. - Study error mitigation and
quantum error correction. - Explore tools such as Stim where relevant to
error-correction experimentation. - Understand fault-tolerant quantum
computing at a conceptual and technical level appropriate to the
learner's progress.

**Software engineering and ecosystem** - Build more substantial quantum
software projects. - Improve project structure, testing, documentation
and reproducibility. - Explore open-source quantum software communities
and make a contribution when ready. - Gain practical familiarity with
relevant quantum SDKs and cloud access models.

**Application domains** - Investigate optimisation and logistics
problems, including supply-chain use cases. - Consider financial
services or other enterprise domains as alternatives. - Use classical
baselines and business-relevant success criteria to judge whether a
quantum approach is meaningful.

#### Year 2 evidence and deliverables

-   Two substantial portfolio projects, ideally including one
    optimisation or logistics-oriented project.
-   Documented classical-versus-quantum comparisons.
-   At least one project using a realistic noise or hardware constraint.
-   A deeper understanding of QEC and fault tolerance.
-   Open-source contribution or equivalent evidence of engagement with
    the quantum ecosystem, if appropriate.
-   A clear candidate domain specialisation supported by evidence.

#### Year 2 milestone

By July 2028, the learner should be able to implement and evaluate
selected quantum algorithms, explain their limitations, work with
relevant hardware/software constraints and demonstrate practical
application work.

### Year 3 --- Hybrid quantum-classical architecture and specialisation

**Planning period:** August 2028 -- July 2029\
**Primary outcome:** Become credible for quantum software engineering
and hybrid quantum-classical architecture opportunities.

#### Learning objectives

**Hybrid application architecture** - Design patterns in which classical
systems prepare data, orchestrate workloads and process results. -
Understand how quantum workloads can be exposed through APIs and service
boundaries. - Evaluate where a quantum component belongs in an
end-to-end application. - Understand asynchronous execution, job
management, retries, monitoring and failure handling.

**Cloud integration** - Investigate relevant cloud quantum services and
provider ecosystems. - Integrate quantum workloads with cloud compute,
storage, data processing and orchestration services. - Apply enterprise
security, identity, networking, governance and operational
considerations. - Evaluate provider portability, vendor dependencies,
service availability and cost.

**Architecture evaluation** - Assess problem suitability before
proposing quantum computing. - Compare classical, quantum and hybrid
alternatives. - Evaluate performance, scalability, reliability, latency,
cost, security and operational complexity. - Make evidence-based
architecture decisions and communicate trade-offs to technical and
business stakeholders.

**Specialisation** - Develop a focused proof of concept in
logistics/supply-chain optimisation, financial services or another
justified domain. - Use the user's enterprise architecture and domain
experience as a differentiator. - Document business context,
assumptions, algorithm choice, classical baseline, results and
limitations.

**Career preparation** - Build a portfolio that demonstrates both
quantum software implementation and architecture judgement. - Prepare
technical case studies and a clear professional narrative. - Build
relationships in the UK quantum ecosystem. - Track relevant roles and
required skills. - Target relevant quantum software companies, quantum
hardware/software providers, financial institutions and consultancies
when role requirements align.

#### Illustrative hybrid architecture pattern

A possible future architecture to investigate is:

1.  Enterprise application or business process.
2.  Classical cloud/data layer for data preparation and orchestration.
3.  Quantum application layer implementing the algorithm and circuit.
4.  Quantum simulator or hardware provider.
5.  Classical post-processing, validation and decision support.
6.  Results returned to the enterprise application.

This is a conceptual pattern, not a prescribed design. Actual
architectures must be driven by the use case, provider capabilities and
operational requirements.

#### Year 3 evidence and deliverables

-   An enterprise-grade hybrid quantum-classical proof of concept.
-   Architecture diagrams and decision records.
-   Classical baseline and measured evaluation.
-   Documented operational, security, cost and reliability
    considerations.
-   A specialised portfolio case study.
-   CV and professional profile aligned to target roles.
-   Evidence of networking and market research.

#### Year 3 milestone

By July 2029, the learner should be ready to pursue suitable quantum
software engineering and hybrid architecture roles, with a credible
portfolio and the ability to explain when quantum computing is useful,
how to implement it and how to integrate it into enterprise systems.

## 7. Certification strategy

Certifications are intended to provide recognised evidence of learning.
The sequence below is the agreed target order, subject to checking
current course and exam availability, titles and objectives before
enrolment.

### Credential 1 --- IBM Basics of Quantum Information

**Purpose:** Validate foundational understanding of quantum information,
states, measurements, circuits and entanglement.

**Target:** December 2026 / January 2027, subject to readiness.

### Credential 2 --- IBM Use a Quantum Computer Today

**Purpose:** Add practical familiarity with quantum computing workflows,
Qiskit components and execution concepts.

**Target:** Around February / March 2027, subject to readiness and
current badge availability.

### Credential 3 --- IBM Certified Quantum Computation using Qiskit v2.X Developer -- Associate

**Purpose:** Demonstrate more substantial practical knowledge of Qiskit
development, circuits, execution, Runtime concepts and related tooling.

**Target:** Approximately April--July 2027, depending on coverage of the
published exam objectives and demonstrated readiness.

**Preparation principle:** The examination is broader than the topics
covered in the first 16 weeks. Preparation should be integrated into the
learning programme, not rushed. Use the current official exam guide as
the source of truth for objectives and requirements.

### Additional credentials and learning paths

Consider further IBM learning paths in quantum algorithms, quantum
hardware and error correction when they align with the roadmap. They are
optional learning milestones, not a requirement to accumulate badges.

### Certification decision rules

-   Verify current titles, availability, prerequisites, costs and exam
    objectives before booking.
-   Do not schedule an exam solely because a target month has arrived.
-   Assess readiness against official objectives and practical
    implementation ability.
-   Keep project evidence alongside badges; a credential alone is not
    proof of engineering capability.

## 8. Portfolio strategy

Build a coherent portfolio in the existing `NGogireddy/pythonlabs`
GitHub repository. Prefer meaningful, documented projects over a large
number of disconnected exercises.

  -----------------------------------------------------------------------
  Project                 Intended evidence       Status / target
  ----------------------- ----------------------- -----------------------
  Quantum Operator        Operators, matrix       Completed in Week 16
  Explorer                representations,        
                          composition, unitarity, 
                          state application and   
                          tests                   

  Quantum Information     Teleportation,          Year 1
  Protocols               superdense coding, Bell 
                          correlations and        
                          protocol validation     

  Quantum Algorithm       Selected query          Year 1
  Explorer                algorithms, Grover, QFT 
                          and algorithm           
                          evaluation              

  Quantum Hardware        Noise, transpilation,   Year 1--2
  Experimentation         circuit depth and       
                          simulator/hardware      
                          comparison              

  Advanced Quantum        VQE, QAOA, optimisation Year 2
  Applications            or selected QML         
                          experiment              

  Hybrid                  Classical baseline,     Year 2--3
  Quantum-Classical       quantum component,      
  Optimisation            orchestration and       
                          evaluation              

  Enterprise Hybrid       Cloud integration,      Year 3
  Architecture PoC        service boundaries,     
                          operational design and  
                          architecture decisions  
  -----------------------------------------------------------------------

Every substantial project should ideally include: - Clear problem
statement and intended outcome. - Explanation of the relevant quantum
concept. - Reproducible implementation and environment/dependency
information. - Tests and validation. - Results and interpretation. -
Limitations and classical comparison where relevant. - A concise README
explaining what the project demonstrates.

## 9. Learning and collaboration agreement

The following is the default working method for future learning
sessions.

### Objective-led learning

-   Begin with an objective or problem, not a long tutorial.
-   The learner attempts the task independently.
-   Do not automatically provide hints or implementation steps.
-   The learner asks for help when needed.
-   Provide targeted guidance, not an unsolicited full solution.
-   Review the reasoning and implementation after the attempt.

### Conceptual and implementation balance

-   Continue explaining concepts and mathematical foundations.
-   Give opportunities to recall and apply implementation patterns.
-   Reinforce APIs when useful; do not expect memorisation of every API.
-   Encourage use of official documentation and reliable references.
-   Include appropriate tests and edge cases.

### Session length and pace

-   A session of approximately 45--60 minutes is a flexible guide, not a
    daily obligation.
-   The learner may be busy and may skip days.
-   No backlog should accumulate.
-   Stop or pause when tired or when the learning is no longer
    productive.
-   Adjust weekly objectives to actual progress.

### Reviews and documentation

-   Use short cumulative reviews at meaningful milestones.
-   Avoid repetitive drills that do not add value.
-   Produce weekly or milestone Markdown notes where useful.
-   Commit meaningful project milestones to GitHub.
-   Review the roadmap approximately every four weeks and formally each
    quarter.

## 10. Risks, assumptions and controls

  -----------------------------------------------------------------------
  Risk or assumption                  Response
  ----------------------------------- -----------------------------------
  Quantum commercial maturity may     Treat three years as a readiness
  take longer than expected           horizon; review the market
                                      quarterly

  Quantum roles may evolve or be      Build differentiated domain,
  affected by AI automation           architecture, integration and
                                      evaluation skills

  Current hardware may not            Learn hardware constraints and use
  demonstrate practical advantage     simulators; avoid overstating
                                      results

  Certification objectives or product Verify current official IBM
  names may change                    documentation before committing

  Learning pace may vary due to work  Use flexible, milestone-based
  and personal commitments            progress rather than rigid daily
                                      targets

  Advanced mathematics may expose     Address prerequisites when they
  gaps                                become relevant; do not attempt to
                                      master all mathematics upfront

  Quantum applications may not        Always establish a classical
  outperform classical solutions      baseline and evaluate honestly

  Cloud provider offerings may change Keep architecture principles
                                      portable and review provider
                                      capabilities periodically
  -----------------------------------------------------------------------

## 11. Review framework

At each monthly review, assess:

1.  What objectives were completed?
2.  What can the learner now explain without assistance?
3.  What can the learner independently implement?
4.  Which implementation patterns or APIs need reinforcement?
5.  What tests and evidence demonstrate correctness?
6.  What remains unclear or needs further depth?
7.  Is the pace sustainable?
8.  Does the next month's focus still support the three-year objective?

At each quarterly review, additionally assess:

-   Whether the career direction remains appropriate.
-   Whether quantum technology and the UK job market have materially
    changed.
-   Whether the certification sequence remains relevant.
-   Whether the candidate specialisation is still promising.
-   Whether the next quarter should change emphasis.

## 12. Decision log

  -----------------------------------------------------------------------
  Decision                            Agreed position
  ----------------------------------- -----------------------------------
  Career objective                    Quantum Software Engineering /
                                      Hybrid Cloud Quantum Architecture

  Actual learning start               August 2026; original July date was
                                      inaccurate

  Strategic horizon                   Approximately three years, through
                                      July 2029

  Learning method                     Objective-led, independent
                                      attempts, targeted guidance on
                                      request

  Implementation confidence           Explicit learning priority
                                      alongside conceptual understanding

  Quantum architecture timing         Build quantum capability and
                                      understand limitations before
                                      making architecture the main focus

  Cloud integration                   Strengthen progressively, with
                                      greater emphasis in Years 2 and 3

  Candidate domain                    Logistics/supply chain is
                                      promising; keep alternatives open

  Certification order                 IBM Basics of Quantum Information →
                                      IBM Use a Quantum Computer Today →
                                      IBM Qiskit v2.X Developer Associate

  Daily coding drills                 Not mandatory; do not reinstate the
                                      original interview-drill ritual

  Learning pace                       Flexible; no rigid daily quota or
                                      backlog

  Portfolio                           Maintain coherent projects in
                                      `NGogireddy/pythonlabs`

  Review cadence                      Monthly check-ins and quarterly
                                      strategic reviews
  -----------------------------------------------------------------------

## 13. Baseline version and change control

This document represents the agreed working baseline as of December
2026.

When updating it: - Preserve the original career objective unless there
is an explicit decision to change it. - Record material changes in the
decision log. - Distinguish completed capabilities from topics merely
introduced. - Use evidence from projects, tests and independent
explanations. - Do not change the strategic roadmap merely because a
weekly plan slips. - Allow the detailed monthly plan to change without
rewriting the three-year strategy.

**Next immediate plan:** December 2026 -- February 2027 learning plan,
maintained as a separate document.
