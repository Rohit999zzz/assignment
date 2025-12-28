"""Custom exceptions for the content generation system."""


class ContentGenerationError(Exception):
    """Base exception for content generation errors."""
    pass


class ParseError(ContentGenerationError):
    """Error during data parsing."""
    pass


class ValidationError(ContentGenerationError):
    """Error during data validation."""
    pass


class GenerationError(ContentGenerationError):
    """Error during content generation."""
    pass


class AssemblyError(ContentGenerationError):
    """Error during page assembly."""
    pass


class OrchestrationError(ContentGenerationError):
    """Error during orchestration."""
    pass

