variable "aws_region" {
  description = "AWS region"
  default     = "ap-south-1"
}

variable "github_org" {
  description = "GitHub username or organization"
  type        = string
}

variable "github_repo" {
  description = "GitHub repository name"
  type        = string
}