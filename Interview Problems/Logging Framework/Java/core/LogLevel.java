package core;

/**
 * Enum representing log severity levels with numeric priority values.
 */
public enum LogLevel {
    DEBUG(1),
    INFO(2),
    WARNING(3),
    ERROR(4),
    FATAL(5);

    private final int priority;

    LogLevel(int priority) {
        this.priority = priority;
    }

    public int getPriority() {
        return priority;
    }

    public boolean isGreaterOrEqual(LogLevel other) {
        return other != null && this.priority >= other.priority;
    }
}
