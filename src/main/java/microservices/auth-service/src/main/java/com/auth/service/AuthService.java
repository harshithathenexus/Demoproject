package com.auth.service;

import com.auth.dto.AuthResponse;
import com.auth.dto.LoginRequest;
import com.auth.dto.UserResponse;
import com.auth.entity.User;
import com.auth.exception.InvalidCredentialsException;
import com.auth.repository.UserRepository;
import com.auth.security.JwtTokenProvider;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

@Service
public class AuthService {

    private static final Logger logger = LoggerFactory.getLogger(AuthService.class);

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private PasswordEncoder passwordEncoder;

    @Autowired
    private JwtTokenProvider jwtTokenProvider;

    public AuthResponse login(LoginRequest request) {
        logger.info("Login attempt for: {}", request.getUsername());

        User user = userRepository.findByUsername(request.getUsername())
                .or(() -> userRepository.findByEmail(request.getUsername()))
                .orElseThrow(() -> new InvalidCredentialsException("Invalid username or password"));

        if (!passwordEncoder.matches(request.getPassword(), user.getPassword())) {
            throw new InvalidCredentialsException("Invalid username or password");
        }

        if (!user.getIsActive()) {
            throw new InvalidCredentialsException("Account is inactive");
        }

        String token = jwtTokenProvider.generateToken(user.getUsername(), user.getId());
        logger.info("Login successful for user: {}", user.getUsername());

        return new AuthResponse(token, jwtTokenProvider.getExpirationTime(), new UserResponse(user));
    }

    public boolean validateToken(String token) {
        return jwtTokenProvider.validateToken(token);
    }
}
