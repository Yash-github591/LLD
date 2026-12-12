package core;

import java.time.Instant;

/**
 * Immutable data class representing a single log entry.
 * Uses the Builder pattern for clean, flexible construction.
 */
public class LogMessage {
    private final Instant timestamp;
    private final LogLevel level;
    private final String message;
    private final String source;

    private LogMessage(Builder builder) {
        this.timestamp = builder.timestamp != null ? builder.timestamp : Instant.now();
        this.level = builder.level != null ? builder.level : LogLevel.INFO;
        this.message = builder.message != null ? builder.message : "";
        this.source = builder.source != null ? builder.source : "Unknown";
    }

    public Instant getTimestamp() { return timestamp; }
    public LogLevel getLevel() { return level; }
    public String getMessage() { return message; }
    public String getSource() { return source; }

    @Override
    public String toString() {
        return "[" + level + "] " + timestamp + " [" + source + "] - " + message;
    }

    public static class Builder {
        private Instant timestamp;
        private LogLevel level;
        private String message;
        private String source;

        public Builder timestamp(Instant timestamp) {
            this.timestamp = timestamp;
            return this;
        }

        public Builder level(LogLevel level) {
            this.level = level;
            return this;
        }

        public Builder message(String message) {
            this.message = message;
            return this;
        }

        public Builder source(String source) {
            this.source = source;
            return this;
        }

        public LogMessage build() {
            return new LogMessage(this);
        }
    }
}
