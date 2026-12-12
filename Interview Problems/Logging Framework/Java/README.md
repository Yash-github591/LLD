# Logging Framework — Low-Level Design (LLD) Study Guide

## 1. Introduction

A **Logging Framework** is a core infrastructure component used by applications to record runtime events, diagnostic information, warnings, and errors in a structured, configurable, and reliable way. Instead of scattering raw `System.out.println()` statements throughout a codebase, a logging framework decouples _what_ is being logged from _how_ it is formatted, _which_ messages are kept, and _where_ they are stored (console, files, or databases).

This repository provides a thread-safe, extensible Java implementation of a logging framework designed as a Low-Level Design (LLD) reference, demonstrating OOP principles, SOLID design, and classic design patterns.

## 2. Functional Requirements

1. **Multi-Level Logging:** Support five severity levels (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `FATAL`) ordered by priority, exposed through level-specific methods (`debug()`, `info()`, `warning()`, `error()`, `fatal()`) and a generic `log(LogLevel, String)` method.
2. **Dynamic Level Configuration:** Allow configuring and updating the logger's minimum log level at runtime via `setLevel()` or `LogConfiguration`, dropping any message whose priority is below the configured threshold.
3. **Multiple Output Destinations (Appenders):** Support attaching one or more appenders (`ConsoleAppender`, `FileAppender`, `DatabaseAppender`) to a logger so a single log event can be routed to multiple destinations, each with its own independent level threshold (`isEnabled()`).
4. **Customizable Formatting:** Allow each appender to use a pluggable `LogFormatter` (`SimpleFormatter`, `DetailedFormatter`) supporting customizable output patterns (e.g., `[%LEVEL] %TIMESTAMP - %MESSAGE` or `[%LEVEL] %TIMESTAMP [%SOURCE] - %MESSAGE`) and custom date/time formats.
5. **Extensible Filtering:** Support dynamically adding and removing `LogFilter` instances (`LevelFilter` for minimum severity, `SourceFilter` to include or exclude specific packages/classes), evaluated sequentially with early termination if any filter rejects the message.
6. **Structured Log Messages:** Construct immutable `LogMessage` objects containing the message text, severity level, timestamp, and calling source class name.
7. **Thread Safety:** Handle concurrent log calls from multiple threads safely without race conditions or corrupted output.
8. **Graceful Degradation & Validation:** Validate inputs (log levels, format patterns, filter parameters) with safe defaults and handle I/O or database failures gracefully (e.g., fallback to file or console/`System.err`) without crashing the host application.

## 3. System Design & Architecture

### 3.1 Layered Architecture

The framework is organized into five decoupled layers:

- **Client Layer (`main`):** Application code interacts only with the `Logger` interface.
- **Core Orchestration (`core`):** `LoggerImpl` manages thread safety, threshold checks, `LogMessage` creation (via `Builder`), and coordinates filters and appenders.
- **Filtering Layer (`filters`):** A chain of `LogFilter` rules that decide whether a `LogMessage` should proceed or be dropped.
- **Output Layer (`appenders`):** Pluggable `LogAppender` strategies that write messages to specific destinations (Console, File, Database).
- **Formatting Layer (`formatters`):** Pluggable `LogFormatter` strategies attached to each appender to control how a `LogMessage` is serialized into text.

### 3.2 Logging Execution Pipeline

```text
Application / Client
        │  logger.info("User logged in")
        ▼
┌──────────────────────────────────────────────────────────┐
│                     LoggerImpl (sync)                    │
│  1. Level Check: level >= logger.level? ──(No)──▶ Drop   │
│  2. Build immutable LogMessage (timestamp, level, src)   │
└───────────────────────────┬──────────────────────────────┘
                            ▼
┌──────────────────────────────────────────────────────────┐
│            Filter Chain (Chain of Responsibility)        │
│   [LevelFilter] ──▶ [SourceFilter] ──▶ ...               │
│          └─ Any returns false? ──▶ Early Return (Drop)   │
└───────────────────────────┬──────────────────────────────┘
                            ▼
┌──────────────────────────────────────────────────────────┐
│               Appenders (Strategy Pattern)               │
│   For each appender where appender.isEnabled(level):     │
│                                                          │
│   ├──▶ ConsoleAppender  ──▶ LogFormatter ──▶ stdout/err  │
│   ├──▶ FileAppender     ──▶ LogFormatter ──▶ demo.log    │
│   └──▶ DatabaseAppender ──▶ PreparedStmt ──▶ DB Table    │
└──────────────────────────────────────────────────────────┘
```

### 3.3 UML Class Diagram

```mermaid
classDiagram
    namespace Client {
        class LoggingDemo {
            +main(args: String[]) void
            -demoBasicLogging() void
            -demoMultipleAppenders() void
            -demoCustomFormatters() void
            -demoFilters() void
            -demoThreadSafety() void
        }
    }

    namespace Core {
        class Logger {
            <<interface>>
            +debug(message: String) void
            +info(message: String) void
            +warning(message: String) void
            +error(message: String) void
            +fatal(message: String) void
            +log(level: LogLevel, message: String) void
            +setLevel(level: LogLevel) void
            +addAppender(appender: LogAppender) void
            +addFilter(filter: LogFilter) void
            +removeFilter(filter: LogFilter) void
            +getAppenders() List~LogAppender~
            +getFilters() List~LogFilter~
        }

        class LoggerImpl {
            -name: String
            -level: LogLevel
            -appenders: List~LogAppender~
            -filters: List~LogFilter~
            +LoggerImpl()
            +LoggerImpl(name: String)
            +LoggerImpl(name: String, addDefaultAppender: boolean)
            +LoggerImpl(name: String, config: LogConfiguration)
            +getName() String
            +getLevel() LogLevel
            -getCallingClass() String
        }

        class LogConfiguration {
            -rootLevel: LogLevel
            +LogConfiguration()
            +LogConfiguration(rootLevel: LogLevel)
            +getRootLevel() LogLevel
            +setRootLevel(rootLevel: LogLevel) void
            +toString() String
        }

        class LogLevel {
            <<enumeration>>
            DEBUG(1)
            INFO(2)
            WARNING(3)
            ERROR(4)
            FATAL(5)
            +getPriority() int
            +isGreaterOrEqual(other: LogLevel) boolean
        }

        class LogMessage {
            -timestamp: Instant
            -level: LogLevel
            -message: String
            -source: String
            +getTimestamp() Instant
            +getLevel() LogLevel
            +getMessage() String
            +getSource() String
            +toString() String
        }

        class LogMessageBuilder {
            -timestamp: Instant
            -level: LogLevel
            -message: String
            -source: String
            +timestamp(timestamp: Instant) LogMessageBuilder
            +level(level: LogLevel) LogMessageBuilder
            +message(message: String) LogMessageBuilder
            +source(source: String) LogMessageBuilder
            +build() LogMessage
        }
    }

    namespace Filters {
        class LogFilter {
            <<interface>>
            +shouldLog(message: LogMessage) boolean
            +setLevel(level: LogLevel) void
            +getLevel() LogLevel
        }

        class LevelFilter {
            -level: LogLevel
            +LevelFilter()
            +LevelFilter(level: LogLevel)
        }

        class SourceFilter {
            -sourcePattern: String
            -include: boolean
            -level: LogLevel
            +SourceFilter(sourcePattern: String, include: boolean)
            +getSourcePattern() String
            +setSourcePattern(sourcePattern: String) void
            +isInclude() boolean
            +setInclude(include: boolean) void
        }
    }

    namespace Appenders {
        class LogAppender {
            <<interface>>
            +append(message: LogMessage) void
            +setLevel(level: LogLevel) void
            +getLevel() LogLevel
            +isEnabled(level: LogLevel) boolean
            +setFormatter(formatter: LogFormatter) void
            +getFormatter() LogFormatter
        }

        class ConsoleAppender {
            -level: LogLevel
            -formatter: LogFormatter
            -outputStream: PrintStream
            +ConsoleAppender()
            +ConsoleAppender(level: LogLevel)
            +setOutputStream(outputStream: PrintStream) void
        }

        class FileAppender {
            -level: LogLevel
            -formatter: LogFormatter
            -filePath: String
            -writer: PrintWriter
            +FileAppender(filePath: String)
            +FileAppender(filePath: String, level: LogLevel)
            -initializeWriter() void
        }

        class DatabaseAppender {
            -level: LogLevel
            -formatter: LogFormatter
            -connection: Connection
            -tableName: String
            -insertStatement: PreparedStatement
            +DatabaseAppender(tableName: String)
            +DatabaseAppender(tableName: String, level: LogLevel)
            +setConnection(connection: Connection) void
            +getTableName() String
            +close() void
            -initializeStatement() void
        }
    }

    namespace Formatters {
        class LogFormatter {
            <<interface>>
            +format(message: LogMessage) String
            +setPattern(pattern: String) void
            +getPattern() String
            +setDateFormat(dateFormat: String) void
        }

        class SimpleFormatter {
            -pattern: String
            -dateFormat: String
            -dateTimeFormatter: DateTimeFormatter
            +SimpleFormatter()
            +SimpleFormatter(pattern: String)
        }

        class DetailedFormatter {
            -pattern: String
            -dateFormat: String
            -dateTimeFormatter: DateTimeFormatter
            +DetailedFormatter()
            +DetailedFormatter(pattern: String)
        }
    }

    %% ==================== PATTERN NOTES ====================
    note for LogFilter "Chain of Responsibility Pattern"
    note for LogAppender "Strategy Pattern"
    note for LogFormatter "Strategy Pattern"
    note for LogMessageBuilder "Builder Pattern"

    %% ==================== RELATIONSHIPS ====================
    LoggingDemo ..> Logger : uses
    Logger <|.. LoggerImpl : implements
    LoggerImpl --> LogConfiguration : uses
    LoggerImpl o-- "0..*" LogAppender : has multiple
    LoggerImpl o-- "0..*" LogFilter : has multiple

    LogMessageBuilder ..> LogMessage : creates
    LogMessage *-- LogLevel : contains

    LogAppender --> LogFormatter : uses
    LogAppender <|.. ConsoleAppender : implements
    LogAppender <|.. FileAppender : implements
    LogAppender <|.. DatabaseAppender : implements

    LogFilter <|.. LevelFilter : implements
    LogFilter <|.. SourceFilter : implements

    LogFormatter <|.. SimpleFormatter : implements
    LogFormatter <|.. DetailedFormatter : implements
```

## 4. Project Structure

```text
LoggingFramework/
├── core/
│   ├── LogLevel.java
│   ├── LogMessage.java
│   ├── LogConfiguration.java
│   ├── Logger.java
│   ├── LoggerImpl.java
│   ├── LogAppender.java
│   ├── LogFormatter.java
│   └── LogFilter.java
├── appenders/
│   ├── ConsoleAppender.java
│   ├── FileAppender.java
│   └── DatabaseAppender.java
├── formatters/
│   ├── SimpleFormatter.java
│   └── DetailedFormatter.java
├── filters/
│   ├── LevelFilter.java
│   └── SourceFilter.java
└── main/
    └── LoggingDemo.java
```

## 5. Core Use Cases & Execution Flow

1. **Basic Logging:** `logger.info("msg")` -> `LoggerImpl.log()` -> checks `level.isGreaterOrEqual(this.level)` -> builds immutable `LogMessage` -> runs filter chain -> sends to enabled appenders -> formats & writes.
2. **Configuration:** `logger.setLevel(LogLevel.WARNING)` dynamically updates the threshold for future `log()` calls.
3. **Multi-Threaded Logging:** `synchronized` logging methods + `Collections.synchronizedList` for appenders and filters prevent race conditions and data corruption.
4. **Filtering:** Iterates through `filters`; if any `filter.shouldLog(msg)` returns `false`, execution terminates early (message dropped).

## 6. Design Patterns Used

- **Strategy Pattern:** Interchangeable `LogAppender` (Console, File, Database) and `LogFormatter` (Simple, Detailed) implementations.
- **Chain of Responsibility:** Sequential `LogFilter` processing with early termination on the first rejection.
- **Builder Pattern:** Fluent construction of immutable `LogMessage` objects.

## 7. SOLID Principles Applied

- **Single Responsibility (SRP):** `Logger` orchestrates logging, `LogAppender` handles output, `LogFormatter` handles formatting, `LogFilter` handles filtering.
- **Open/Closed (OCP):** Add new appenders, formatters, or filters by implementing interfaces—no changes to `LoggerImpl`.
- **Liskov Substitution (LSP):** Any `LogAppender`, `LogFormatter`, or `LogFilter` can be swapped seamlessly.
- **Interface Segregation (ISP):** Small, focused interfaces with only the methods needed for their role.
- **Dependency Inversion (DIP):** `LoggerImpl` depends on `LogAppender`, `LogFormatter`, and `LogFilter` abstractions, not concrete classes.

## 8. UML Relationships Cheatsheet

- **Association** (_"I work with you"_): `LoggerImpl` uses `LogConfiguration`; `LogAppender` uses `LogFormatter`.
- **Aggregation** (_"I have you, but you are not mine"_): `LoggerImpl` has multiple `LogAppender` and `LogFilter` instances (they can exist independently or be shared).
- **Composition** (_"You are mine and only mine"_): `LogMessage` contains its `LogLevel` and data fields.

## 9. Edge Cases & Graceful Degradation

- **Concurrency:** Synchronized methods & thread-safe collections.
- **Invalid Log Levels / Format Patterns:** Validate inputs and fall back to safe defaults (`ERROR` level or `SimpleFormatter`).
- **Database / File Failures:** Catch `SQLException` / `IOException` and fall back to file or `System.err` so logging failures never crash the main application.

## 10. How to Compile & Run

From inside the `LoggingFramework/` directory:

```bash
javac core/*.java formatters/*.java filters/*.java appenders/*.java main/*.java
java main.LoggingDemo
```
