package com.usermgmt.service;

import com.usermgmt.dto.AuthResponse;
import com.usermgmt.dto.LoginRequest;
import com.usermgmt.dto.SignupRequest;
import com.usermgmt.dto.UserResponse;
import com.usermgmt.entity.User;
import com.usermgmt.exception.InvalidCredentialsException;
import com.usermgmt.repository.UserRepository;
import com.usermgmt.security.JwtTokenProvider;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

@Service
public class AuthService {

    private static final Logger logger = LoggerFactory.getLogger(AuthService.class);

    @Autowired
    private UserService userService;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private PasswordEncoder passwordEncoder;

    @Autowired
    private JwtTokenProvider jwtTokenProvider;

    public AuthResponse signup(SignupRequest signupRequest) {
        logger.info("SERVICE: Processing signup for username: {}, email: {}",
                signupRequest.getUsername(), signupRequest.getEmail());

        User user = userService.registerUser(signupRequest);
        logger.info("SERVICE: User registered successfully - ID: {}, Username: {}",
                user.getId(), user.getUsername());

        String token = jwtTokenProvider.generateToken(user.getUsername(), user.getId());
        logger.info("SERVICE: JWT token generated for user: {}", user.getUsername());

        UserResponse userResponse = new UserResponse(user);

        return new AuthResponse(token, jwtTokenProvider.getExpirationTime(), userResponse);
    }

    public AuthResponse login(LoginRequest loginRequest) {
        logger.info("SERVICE: Processing login for username/email: {}", loginRequest.getUsername());

        User user = userRepository.findByUsername(loginRequest.getUsername())
                .or(() -> userRepository.findByEmail(loginRequest.getUsername()))
                .orElseThrow(() -> {
                    logger.error("SERVICE: User not found: {}", loginRequest.getUsername());
                    return new InvalidCredentialsException("Invalid username or password");
                });

        logger.info("SERVICE: User found - ID: {}, Username: {}, Active: {}",
                user.getId(), user.getUsername(), user.getIsActive());

        if (!passwordEncoder.matches(loginRequest.getPassword(), user.getPassword())) {
            logger.error("SERVICE: Invalid password for user: {}", user.getUsername());
            throw new InvalidCredentialsException("Invalid username or password");
        }

        if (!user.getIsActive()) {
            logger.error("SERVICE: Account is inactive for user: {}", user.getUsername());
            throw new InvalidCredentialsException("Account is inactive");
        }

        String token = jwtTokenProvider.generateToken(user.getUsername(), user.getId());
        logger.info("SERVICE: Login successful - JWT token generated for user: {}", user.getUsername());

        UserResponse userResponse = new UserResponse(user);

        return new AuthResponse(token, jwtTokenProvider.getExpirationTime(), userResponse);
    }

    public boolean validateToken(String token) {
        logger.info("SERVICE: Validating JWT token");
        boolean isValid = jwtTokenProvider.validateToken(token);
        logger.info("SERVICE: Token validation result: {}", isValid);
        return isValid;
    }
}
