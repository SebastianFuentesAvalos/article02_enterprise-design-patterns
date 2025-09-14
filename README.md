# Enterprise Design Patterns: Applying Catalog Patterns for Robust Applications

This repository provides practical examples for the article "**Enterprise Design Patterns: Applying Catalog Patterns for Robust Applications**", focusing on patterns from Martin Fowler's *Catalog of Patterns of Enterprise Application Architecture*.

You will find implementations of the Service Layer and Repository patterns using Python, which are fundamental for building scalable and maintainable enterprise applications.

---

## How to Use This Repository

1. **Clone the repository** to your local machine.
2. **Explore the code examples** in `domain.py`, `repository.py`, `service.py`, and `main.py`.
3. **Run the application** from the command line:
   ```bash
   python main.py
   ```
4. **Experiment:** Try adding new patterns or extending the system.

---

## Project Structure

```
article02_enterprise-design-patterns/
│
├── domain.py          # Domain model for User entity
├── repository.py      # Implementation of the Repository pattern
├── service.py         # Implementation of the Service Layer pattern
├── main.py            # Application entry point (Presentation Layer)
├── .gitignore
└── README.md
```

---

## Key Patterns Illustrated

- **Service Layer:** Encapsulates business logic, orchestrating domain objects and repositories.
- **Repository:** Mediates between the domain and data mapping layers, providing an abstraction for data access.

---

## References

- [Patterns of Enterprise Application Architecture](https://martinfowler.com/eaaCatalog/)
- [SOLID Principles](https://en.wikipedia.org/wiki/SOLID)
- [Python Official Docs](https://docs.python.org/3/library/abc.html)

---

## Article and Repository

You can read the accompanying article and find more details here:  
[https://github.com/SebastianFuentesAvalos/article02_enterprise-design-patterns](https://github.com/SebastianFuentesAvalos/article02_enterprise-design-patterns)

---

*Written by Sebastian Fuentes Avalos*