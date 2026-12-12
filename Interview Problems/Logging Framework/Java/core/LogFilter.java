package core;

/**
 * Chain of Responsibility interface for filtering log messages.
 */
public interface LogFilter {
    boolean shouldLog(LogMessage message);
    void setLevel(LogLevel level);
    LogLevel getLevel();
}
