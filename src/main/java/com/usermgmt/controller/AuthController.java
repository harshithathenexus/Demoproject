package com.usermgmt.controller;

import com.usermgmt.dto.AuthResponse;
import com.usermgmt.dto.LoginRequest;
import com.usermgmt.dto.SignupRequest;
import com.usermgmt.service.AuthService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.responses.ApiResponses;
import jakarta.validation.Valid;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping("/api/auth")
@Tag(name = "Authentication", description = "Authentication and Authorization APIs")
public class AuthController {

    private static final Logger logger = LoggerFactory.getLogger(AuthController.class);

    @Autowired
    private AuthService authService;

    @Operation(summary = "Register a new user", description = "Create a new user account and return JWT token")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "201", description = "User registered successfully"),
            @ApiResponse(responseCode = "409", description = "Username or email already exists"),
            @ApiResponse(responseCode = "400", description = "Invalid input data")
    })
    @PostMapping("/signup")
    public ResponseEntity<AuthResponse> signup(@Valid @RequestBody SignupRequest signupRequest) {
        logger.info("=== POST /api/auth/signup - START ===");
        logger.info("Signup attempt for username: {}, email: {}", signupRequest.getUsername(), signupRequest.getEmail());

        try {
            AuthResponse authResponse = authService.signup(signupRequest);

            logger.info("Signup successful for username: {}", signupRequest.getUsername());
            logger.info("Token generated, expires in: {} ms", authResponse.getExpiresIn());
            logger.info("=== POST /api/auth/signup - END ===");
            return new ResponseEntity<>(authResponse, HttpStatus.CREATED);
        } catch (Exception e) {
            logger.error("ERROR in signup - Exception: {}", e.getClass().getSimpleName());
            logger.error("ERROR message: {}", e.getMessage());
            logger.error("ERROR stack trace:", e);
            throw e;
        }
    }

    @Operation(summary = "Login user", description = "Authenticate user and return JWT token")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "Login successful"),
            @ApiResponse(responseCode = "401", description = "Invalid credentials"),
            @ApiResponse(responseCode = "400", description = "Invalid input data")
    })
    @PostMapping("/login")
    public ResponseEntity<AuthResponse> login(@Valid @RequestBody LoginRequest loginRequest) {
        logger.info("=== POST /api/auth/login - START ===");
        logger.info("Login attempt for username/email: {}", loginRequest.getUsername());

        try {
            AuthResponse authResponse = authService.login(loginRequest);

            logger.info("Login successful for user: {}", authResponse.getUser().getUsername());
            logger.info("Token generated, expires in: {} ms", authResponse.getExpiresIn());
            logger.info("=== POST /api/auth/login - END ===");
            return ResponseEntity.ok(authResponse);
        } catch (Exception e) {
            logger.error("ERROR in login - Exception: {}", e.getClass().getSimpleName());
            logger.error("ERROR message: {}", e.getMessage());
            logger.error("ERROR stack trace:", e);
            throw e;
        }
    }

    @Operation(summary = "Validate JWT token", description = "Check if a JWT token is valid")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "Token validated"),
            @ApiResponse(responseCode = "401", description = "Invalid or expired token")
    })
    @GetMapping("/validate")
    public ResponseEntity<Map<String, Object>> validateToken(@RequestHeader("Authorization") String token) {
        logger.info("=== GET /api/auth/validate - START ===");
        logger.info("Validating token");

        try {
            String jwtToken = token.substring(7);
            boolean isValid = authService.validateToken(jwtToken);

            Map<String, Object> response = new HashMap<>();
            response.put("valid", isValid);

            logger.info("Token validation result: {}", isValid);
            logger.info("=== GET /api/auth/validate - END ===");
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            logger.error("ERROR in validateToken - Exception: {}", e.getClass().getSimpleName());
            logger.error("ERROR message: {}", e.getMessage());
            logger.error("ERROR stack trace:", e);
            throw e;
        }
    }
}
